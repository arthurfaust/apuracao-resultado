import json
import requests
from apuracao_resultado.cotacao.modelos import Cotacao

URL_BASE = "https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/"

def obter_cotacoes(data_inicial: str, data_final: str) -> list[Cotacao]:
    url = (
        URL_BASE
        +"CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)"
        +f"?@dataInicial='{data_inicial}'&@dataFinalCotacao='{data_final}'&$format=json"
    )
    
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    dados = response.json()

    # forma curta -> cotacoes = [Cotacao.da_api(item) for item in dados['value']]
    cotacoes = []
    for item in dados['value']:
        cotacao = Cotacao.da_api(item)
        cotacoes.append(cotacao)

    #print(json.dumps(dados, indent=2, ensure_ascii=False))
    return cotacoes

def main() -> None:

    data_inicial = input('Insira a data inicial da cotação que deseja buscar (MM-DD-AAAA)').strip()
    data_final = input('Insira a data final da cotação que deseja buscar (MM-DD-AAAA)').strip()

    cotacoes = obter_cotacoes(data_inicial, data_final)
    
    print(f"{len(cotacoes)} encontradas:")
    for cotacao in cotacoes:
        print(cotacao)

if __name__ == "__main__":
    main()