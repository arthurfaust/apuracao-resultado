import json
import logging
import requests
import sqlite3
from datetime import date
from .modelos import Cotacao

URL_BASE = "https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/"

class ClienteBCB:
    def __init__(self, timeout: float = 30):
        self.timeout = timeout 

    def cotacao_periodo(self, data_inicial: str, data_final: str) -> list[Cotacao]:
        url = (
            URL_BASE
            +"CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)"
            +f"?@dataInicial='{data_inicial}'&@dataFinalCotacao='{data_final}'&$format=json"
        )

        dados = self._buscar(url)
        #print(dados)
        #print(json.dumps(dados, indent=2, ensure_ascii=False))

        cotacoes = []
        for item in dados:
            cotacao = Cotacao.da_api(item)
            cotacoes.append(cotacao)

        return cotacoes

    def _buscar(self, url: str) -> list[dict]:
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            return response.json()['value']
        
        except requests.RequestException as erro:
            raise RuntimeError(f"Erro ao buscar dados do BCB: {erro}") from erro
        

