import csv
import logging
from decimal import Decimal
from pathlib import Path
from .cotacao.cliente import ClienteBCB
from .persistence.db_config import init_database
from .persistence.repository import gravar_cotacoes
from .persistence.repository import gravar_movimentacoes

def texto_ou_none(texto):
    texto = texto.strip()
    return texto if texto else None

def para_inteiro(texto, casas) -> int:
    """'-2018.75' com 2 casas -> -201875 (exato, sem ponto flutuante)"""
    texto = texto.strip()
    if not texto:
        return None
    valor = Decimal(texto).scaleb(casas)

    if valor != valor.to_integral_value():
        raise ValueError(f'{texto} tem mais de {casas} casas decimais')
    
    return int(valor)

def main() -> None:
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    # Relative path: src/apuracao_resultado/main.py
    arquivo_csv = Path(__file__).parents[2] / 'data' / 'Extratos_2024_movimentacoes.csv'
    database = Path(__file__).parents[2] / 'data' / 'dados.db'

    conn, cur = init_database(database)
    
    print("-"*78)
    print("Digite uma opção:")
    print("-"*78)
    opcao = str(input("[1] Selecionar/cadastrar cliente \n[2] Buscar cotação\nOpção: ").strip())
    print("-"*78)

    if opcao == "1":
        
        nome_cliente = input('Nome do cliente: ').strip()
        if not nome_cliente:
            raise SystemExit('Nome do cliente não pode ficar vazio.')

        cadastro_cliente = cur.execute("SELECT id_cliente, nome_cliente FROM Clientes WHERE nome_cliente = ?",[nome_cliente]).fetchone()

        if cadastro_cliente:
            id_cliente, nome_cliente = cadastro_cliente
            print(f'Cliente encontrado: {nome_cliente} (id {id_cliente})')
        else:
            cur.execute('INSERT INTO Clientes(nome_cliente) VALUES(?)',[nome_cliente])
            id_cliente = cur.lastrowid
            print(f'Cliente cadastrado: {nome_cliente} (id {id_cliente})')

        arquivo = input('Arquivo .csv: ').strip()
        if not arquivo:
            raise SystemExit('Nenhum arquivo encontrado.')

        ja_carregado = cur.execute("SELECT arquivo FROM Movimentacoes WHERE id_cliente = ?",[id_cliente]).fetchone()
        if ja_carregado == arquivo:
            raise SystemExit('Este arquivo já foi carregado.')

        gravar_movimentacoes(arquivo_csv, id_cliente, conn, cur)

    if opcao == "2":
    
        cliente = ClienteBCB()

        print("Buscar Cotação")
        print("-"*78)
        data_inicial = input('Data inicial (MM-DD-AAAA): ').strip()
        data_final = input('Data final(MM-DD-AAAA): ').strip()
        print("-"*78)
    
        cotacoes = cliente.cotacao_periodo(data_inicial, data_final)
    
        gravar_cotacoes(cotacoes, conn, cur)
    
        logging.info(f"{len(cotacoes)} cotações gravadas:")
        for cotacao in cotacoes:
            logging.info(f"data: {cotacao.data} compra: {cotacao.compra} venda: {cotacao.venda}")

if __name__ == "__main__":
    main()