import csv
import sqlite3
from decimal import Decimal
from pathlib import Path

# Relative path: src/main.py
arquivo_csv = Path(__file__).parent.parent / 'data' / 'Extratos_2024_movimentacoes.csv'
database = Path(__file__).parent.parent / 'data' / 'dados.db'

def texto_ou_none(texto):
    texto = texto.strip()
    return texto if texto else None

def para_inteiro(texto, casas):
    """'-2018.75' com 2 casas -> -201875 (exato, sem ponto flutuante)"""
    texto = texto.strip()
    if not texto:
        return None
    valor = Decimal(texto).scaleb(casas)

    if valor != valor.to_integral_value():
        raise ValueError(f'{texto} tem mais de {casas} casas decimais')
    
    return int(valor)

nome_cliente = input('Nome do cliente: ').strip()
if not nome_cliente:
    raise SystemExit('Nome do cliente não pode ficar vazio.')

with open(arquivo_csv, 'r') as file:
    reader = csv.reader(file)
    
    next(reader)

    conn = sqlite3.connect(database)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Clientes(
            id_cliente INTEGER PRIMARY KEY,
            nome_cliente TEXT NOT NULL UNIQUE COLLATE NOCASE
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Movimentacoes(
            id_operacao INTEGER PRIMARY KEY,
            id_cliente INTEGER NOT NULL,
            banco TEXT NOT NULL,
            data_operacao TEXT NOT NULL,
            data_liquidacao TEXT,
            tipo_lancamento TEXT NOT NULL,
            tipo_apuracao TEXT,
            tipo_investimento TEXT,
            ticker TEXT,
            historico TEXT,
            quantidade INTEGER,
            moeda TEXT NOT NULL,
            valor_unitario INTEGER,
            valor_total INTEGER,
            taxa_operacao INTEGER,
            arquivo TEXT,
            pagina INTEGER,
            FOREIGN KEY(id_cliente) REFERENCES Clientes(id_cliente)
        )
    """)

    linha = cur.execute("SELECT id_cliente, nome_cliente FROM Clientes WHERE nome_cliente = ?",[nome_cliente]).fetchone()

    if linha:
        id_cliente, nome_cliente = linha
        print(f'Cliente encontrado: {nome_cliente} (id {id_cliente})')
    else:
        cur.execute('INSERT INTO Clientes(nome_cliente) VALUES(?)',[nome_cliente])
        id_cliente = cur.lastrowid
        print(f'Cliente cadastrado: {nome_cliente} (id {id_cliente})')

#with open(arquivo_csv, newline="", encoding='utf-8') as f:
#    leitor = csv.reader(f)
#    cabecalho = next(leitor)
#    
#    conn = sqlite3.connect(database)
#    cur = conn.cursor()
#
#    cur.execute("CREATE TABLE IF NOT EXISTS Clientes(id_cliente INTEGER PRIMARY KEY, nome_cliente TEXT)")
#    cur.execute("""
#        CREATE TABLE IF NOT EXISTS Movimentacoes(id_movimentacao INTEGER PRIMARY KEY, 
#        id_cliente INTEGER, 
#        FOREIGN KEY(id_cliente) REFERENCES Clientes(id_cliente)),
#        banco TEXT,
#        data_operacao DATE
#        data_liquidacao DATE, 
#        valor_movimentacao REAL, 
#        tipo_lanc ENUM,
#        tipo_apuracao ENUM(),
#        tipo_investimento ENUM(),
#        ticker TEXT,
#        historico TEXT,
#        quantidade DECIMAL,
#        moeda TEXT,
#        valor_unitario,
#        valor_total,
#        taxa_operacao,
#        arquivo,
#        pagina
#    """)
#
#    id_ultima_mov = cur.execute("SELECT MAX(id_movimentacao) FROM Movimentacoes WHERE id_cliente = ?",[id_cliente])
#    print(id_ultima_mov)
#
#    cur.executemany("""
#        INSERT INTO Movimentacoes VALUES
#        ()
#    """)
#    #cur.execute("UPDATE Clientes SET nome_cliente = ? WHERE id_cliente = ?",[nome_cliente, 1])
#    
#    print(cur.execute("SELECT * FROM Clientes").fetchall())
#
#    conn.commit()
#    conn.close()
#