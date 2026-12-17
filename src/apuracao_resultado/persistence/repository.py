import csv
import sqlite3
from ..cotacao.modelos import Cotacao

def gravar_cotacoes(cotacoes: list[Cotacao], connection: sqlite3.Connection, cursor = sqlite3.Cursor):
    for cotacao in cotacoes:
        cursor.execute("""
            INSERT INTO Cotacoes(data_cotacao, moeda, ptax_compra_e4, ptax_venda_e4)
            VALUES(?, ?, ?, ?)""",[str(cotacao.data),'USD', str(cotacao.compra), str(cotacao.venda)])

    connection.commit()
    connection.close()

def gravar_movimentacoes(arquivo_csv, id_cliente, connection: sqlite3.Connection, cursor: sqlite3.Cursor):
    with open(arquivo_csv, 'r') as file:
        reader = csv.reader(file)
        cabecalho = next(reader)

        for row in reader:

            row.insert(0,id_cliente)

            cursor.execute("""
                INSERT INTO Movimentacoes(
                    id_cliente,
                    banco,
                    data_operacao,
                    data_liquidacao,
                    tipo_lancamento,
                    tipo_apuracao,
                    tipo_investimento,
                    ticker,
                    historico,
                    quantidade,
                    moeda,
                    valor_unitario,
                    valor_total,
                    taxa_operacao,
                    arquivo,
                    pagina
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",row)
            
        connection.commit()
        connection.close()

def calcular_campos_auxiliares(connection: sqlite3.Connection, cursor: sqlite3.Cursor):
    # Lógica para cálculo de cada campo
    


    cursor.execute("""
        
    """)