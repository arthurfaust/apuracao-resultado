import json
import requests
from .modelos import Cotacao
from .cliente import ClienteBCB

def main() -> None:

    cliente = ClienteBCB()

    data_inicial = input('Insira a data inicial da cotação que deseja buscar (MM-DD-AAAA): ').strip()
    data_final = input('Insira a data final da cotação que deseja buscar (MM-DD-AAAA): ').strip()

    cotacoes = cliente.cotacao_periodo(data_inicial, data_final)
    
    print(f"{len(cotacoes)} encontradas:")
    for cotacao in cotacoes:
        print(cotacao)

if __name__ == "__main__":
    main()