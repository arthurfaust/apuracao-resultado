import csv
import sqlite3

def gravar_csv(arquivo_csv, id_cliente, connection, cursor):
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
   