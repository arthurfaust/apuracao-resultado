import csv
import sqlite3
from pathlib import Path

# Relative path: src/main.py
arquivo_csv = Path(__file__).parent.parent / 'data' / 'Extratos_2024_movimentacoes.csv'
database = Path(__file__).parent.parent / 'data' / 'dados.db'

nome_cliente = 'Eliana'
id_cliente = 1
#print(f"Arquivo CSV: {arquivo_csv}")

with open(arquivo_csv, newline="", encoding='utf-8') as f:
    leitor = csv.reader(f)
    cabecalho = next(leitor)
    
    conn = sqlite3.connect(database)
    cur = conn.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS Clientes(id_cliente INTEGER PRIMARY KEY, nome_cliente TEXT)")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Movimentacoes(id_movimentacao INTEGER PRIMARY KEY, 
        id_cliente INTEGER, 
        FOREIGN KEY(id_cliente) REFERENCES Clientes(id_cliente)),
        banco TEXT,
        data_operacao DATE
        data_liquidacao DATE, 
        valor_movimentacao REAL, 
        tipo_lanc ENUM,
        tipo_apuracao ENUM(),
        tipo_investimento ENUM(),
        ticker TEXT,
        historico TEXT,
        quantidade DECIMAL,
        moeda TEXT,
        valor_unitario,
        valor_total,
        taxa_operacao,
        arquivo,
        pagina
    """)

    id_ultima_mov = cur.execute("SELECT MAX(id_movimentacao) FROM Movimentacoes WHERE id_cliente = ?",[id_cliente])
    print(id_ultima_mov)

    cur.executemany("""
        INSERT INTO Movimentacoes VALUES
        ()
    """)
    #cur.execute("UPDATE Clientes SET nome_cliente = ? WHERE id_cliente = ?",[nome_cliente, 1])
    
    print(cur.execute("SELECT * FROM Clientes").fetchall())

    conn.commit()
    conn.close()