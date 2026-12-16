import sqlite3

def init_database(database) -> tuple:
    conn = sqlite3.connect(database)
    cur = conn.cursor()

    # ------------------------------------------------------
    # Tabelas
    # ------------------------------------------------------
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Clientes(
            id_cliente   INTEGER PRIMARY KEY,
            nome_cliente TEXT NOT NULL UNIQUE COLLATE NOCASE
        );
    """)
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Movimentacoes(
            id_operacao       INTEGER PRIMARY KEY,
            id_cliente        INTEGER NOT NULL,
            banco             TEXT    NOT NULL,
            data_operacao     TEXT    NOT NULL,
            data_liquidacao   TEXT    NOT NULL,
            tipo_lancamento   TEXT    NOT NULL,
            tipo_apuracao     TEXT    NOT NULL,
            tipo_investimento TEXT    NOT NULL,
            ticker            TEXT    NOT NULL,
            historico         TEXT,
            quantidade        TEXT,             -- Verificar tipo
            moeda             TEXT    NOT NULL,
            ptax_operacao     TEXT,
            valor_unitario    TEXT,             -- Verificar tipo
            valor_total       TEXT    NOT NULL, -- Verificar tipo
            taxa_operacao     TEXT,             -- Verificar tipo
            arquivo           TEXT    NOT NULL,
            pagina            INTEGER NOT NULL,
            FOREIGN KEY(id_cliente) REFERENCES Clientes(id_cliente)
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Cotacoes(
            id_cotacao  INTEGER PRIMARY KEY,
            data_cotacao   TEXT NOT NULL,
            moeda          TEXT NOT NULL,
            ptax_compra_e4 TEXT NOT NULL, -- Verificar tipo
            ptax_venda_e4  TEXT NOT NULL  -- Verificar tipo
        );
    """)

    # -----------------------------------------------------------------
    # Views
    # -----------------------------------------------------------------
    cur.execute("""
        CREATE VIEW IF NOT EXISTS v_movimentacoes AS
        SELECT * FROM Movimentacoes 
        JOIN Clientes ON Movimentacoes.id_cliente = Clientes.id_cliente;
    """)

    # -----------------------------------------------------
    # Triggers
    # -----------------------------------------------------
    cur.execute("""
        CREATE TRIGGER IF NOT EXISTS trg_inserir_ptax
        AFTER INSERT ON Movimentacoes
        FOR EACH ROW
        BEGIN
            UPDATE Movimentacoes
            SET ptax_operacao = CASE
                WHEN LOWER(NEW.tipo_lancamento) = 'compra' THEN(
                    SELECT c.ptax_compra_e4
                    FROM Cotacoes c
                    WHERE c.moeda = NEW.moeda AND c.data_cotacao = NEW.data_operacao
                )
                ELSE(
                    SELECT c.ptax_venda_e4
                    FROM Cotacoes c
                    WHERE c.moeda = NEW.moeda AND c.data_cotacao = NEW.data_liquidacao
                )
            END
            WHERE id_operacao = NEW.ID_operacao;
        END;
    """)

    cur.execute("""                                                                   
        CREATE TRIGGER IF NOT EXISTS trg_atualizar_ptax1                                
        AFTER INSERT ON Cotacoes                                                 
        FOR EACH ROW                                                                  
        BEGIN                                                                         
            UPDATE Movimentacoes                                                      
            SET ptax_operacao = CASE                                                  
                WHEN LOWER(Movimentacoes.tipo_lancamento) = 'compra' THEN(                      
                    SELECT c.ptax_compra_e4                                           
                    FROM Cotacoes c                                                   
                    WHERE c.moeda = Movimentacoes.moeda AND c.data_cotacao = Movimentacoes.data_operacao  
                )                                                                     
                ELSE(                                                                 
                    SELECT c.ptax_venda_e4                                            
                    FROM Cotacoes c                                                   
                    WHERE c.moeda = Movimentacoes.moeda AND c.data_cotacao = Movimentacoes.data_liquidacao
                )                                                                     
            END                                                                       
            WHERE moeda = NEW.moeda
            AND (data_operacao = NEW.data_cotacao OR data_liquidacao = NEW.data_cotacao)
            AND LOWER(tipo_lancamento) IN ('compra','venda','juro','juros acumulados','taxa','liquidação antecipada','transferência saída');                                  
        END;                                                                          
    """)                                                                              

    cur.execute("""
        CREATE TRIGGER IF NOT EXISTS trg_atualizar_ptax2
        AFTER UPDATE ON Cotacoes
        FOR EACH ROW
        BEGIN
            UPDATE Movimentacoes
            SET ptax_operacao = CASE
                WHEN LOWER(tipo_lancamento) = 'compra' THEN(
                    SELECT c.ptax_compra_e4
                    FROM Cotacoes c
                    WHERE c.moeda = Movimentacoes.moeda AND c.data_cotacao = Movimentacoes.data_operacao
                )
                ELSE(
                    SELECT c.ptax_venda_e4
                    FROM Cotacoes c
                    WHERE c.moeda = Movimentacoes.moeda AND c.data_cotacao = Movimentacoes.data_liquidacao
                )
            END
            WHERE moeda IN (OLD.moeda, NEW.moeda) 
            AND (data_operacao IN(OLD.data_cotacao, NEW.data_cotacao) OR data_liquidacao IN(OLD.data_cotacao, NEW.data_cotacao))
            AND LOWER(tipo_lancamento) IN ('compra','venda','juro','juros acumulados','taxa','liquidação antecipada','transferência saída');
        END;
    """)

    conn.commit()
    return conn, cur