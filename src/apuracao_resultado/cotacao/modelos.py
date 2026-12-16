from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Self

@dataclass(frozen=True)
class Cotacao:
    """Cotação PTAX de fechamento do dólar (USD/BRL) em dia útil."""
    data: date
    compra: Decimal
    venda: Decimal
    data_hora_cotacao: datetime

    @classmethod
    def da_api(cls, item: dict) -> Self:
        """Cria uma Cotacao a partir de um item da lista 'value' da API."""
        data_hora = converter_data_hora(item['dataHoraCotacao'])
        return cls(
            data= data_hora.date(),
            compra=Decimal(str(item['cotacaoCompra'])), 
            venda=Decimal(str(item['cotacaoVenda'])),
            data_hora_cotacao=data_hora
        )
    
def converter_data_hora(texto: str) -> datetime:
    """Aceita '2026-12-01 13:04:28.065' e também '2026-12-01 13:04:28'."""
    for formato in ("%Y-%m-%d %H:%M:%S.%f", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(texto, formato)
        except ValueError:
            continue
    raise ValueError(f"Formato de data/hora inesperado: {texto!r}")

