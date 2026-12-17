import json
import logging
import requests
from pathlib import Path
from .modelos import Cotacao
from .cliente import ClienteBCB
from ..persistence.db_config import init_database
from ..persistence.repository import gravar_cotacoes

def main() -> None:
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    database = Path(__file__).parents[3] / 'data' / 'dados.db'
    
    conn, cur = init_database(database)

    cliente = ClienteBCB()

    data_inicial = input('Insira a data inicial da cotação que deseja buscar (MM-DD-AAAA): ').strip()
    data_final = input('Insira a data final da cotação que deseja buscar (MM-DD-AAAA): ').strip()

    cotacoes = cliente.cotacao_periodo(data_inicial, data_final)

    gravar_cotacoes(cotacoes, conn, cur)

    logging.info(f"{len(cotacoes)} cotações gravadas:")
    for cotacao in cotacoes:
        logging.info(f"data: {cotacao.data} compra: {cotacao.compra} venda: {cotacao.venda}")

if __name__ == "__main__":
    main()