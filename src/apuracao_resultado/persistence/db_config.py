import sqlite3

def init_database(database) -> tuple:
    conn = sqlite3.connect(database)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Clientes(
            id_cliente   INTEGER PRIMARY KEY,
            nome_cliente TEXT NOT NULL UNIQUE COLLATE NOCASE
        )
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
            valor_unitario    TEXT,             -- Verificar tipo
            valor_total       TEXT    NOT NULL, -- Verificar tipo
            taxa_operacao     TEXT,             -- Verificar tipo
            arquivo           TEXT    NOT NULL,
            pagina            INTEGER NOT NULL,
            FOREIGN KEY(id_cliente) REFERENCES Clientes(id_cliente)
        )
    """)

    cur.execute("""
        CREATE VIEW IF NOT EXISTS v_movimentacoes AS
        SELECT * FROM Movimentacoes 
        JOIN Clientes ON Movimentacoes.id_cliente = Clientes.id_cliente
    """)

    conn.commit()
    return conn, cur