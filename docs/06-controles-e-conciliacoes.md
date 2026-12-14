# 06 — Controles e conciliações

Controles executados automaticamente pelo sistema. Cada um tem resultado `OK`, `DIVERGÊNCIA` (gera pendência) ou `NÃO APLICÁVEL`. Os marcados como **bloqueante** impedem o fechamento enquanto não forem resolvidos ou justificados pelo revisor (RN-32).

## Documento importado

| ID | Controle | Bloqueante |
|---|---|---|
| C-01 | Totais declarados no documento (compras, vendas, rendimentos, YTD) = soma dos lançamentos extraídos. | Sim |
| C-02 | Saldo inicial + entradas − saídas = saldo final (caixa e fundo de sweep). | Sim |
| C-03 | Rendimento acumulado no ano (YTD) do último extrato = soma dos rendimentos do ano naquela conta. | Sim |
| C-04 | Cada lançamento tem página e trecho original. | Não |
| C-05 | Não há documentos com períodos sobrepostos na mesma conta, nem lançamentos repetidos (mesma conta, data, ativo, valor e descrição). | Sim |
| C-06 | Não há lacuna de período entre extratos de uma conta dentro do ano apurado. | Sim |

## Classificação e dados

| ID | Controle | Bloqueante |
|---|---|---|
| C-10 | Todo lançamento do período tem tipo definitivo (nenhum `PENDENTE DE CLASSIFICAÇÃO`). | Sim |
| C-11 | Todo evento que precisa de cotação tem cotação; cotações manuais estão validadas. | Sim |
| C-12 | Data de liquidação não é anterior à data da operação. | Não |
| C-13 | Lista de cotações substitutas (dia sem PTAX) usadas na apuração. | Não (informativo) |
| C-14 | Estornos estão ligados ao evento estornado e se anulam. | Não |

## Posição e custo

| ID | Controle | Bloqueante |
|---|---|---|
| C-20 | Quantidade nunca fica negativa em ordem cronológica (nenhuma venda acima da posição). | Sim |
| C-21 | Toda realização tem custo (RN-18). | Sim |
| C-22 | Quantidade inicial + entradas − saídas = quantidade final, por bem. | Sim |
| C-23 | Custo inicial + aquisições + ajustes − custo baixado = custo final, por bem. | Sim |
| C-24 | Posição calculada × posição do extrato em datas escolhidas: quantidade (deve bater) e custo (diferença explicada, por exemplo, por a instituição usar lotes específicos e o sistema custo médio). | Quantidade: sim. Custo: não. |
| C-25 | Títulos vencidos não permanecem em carteira. | Sim |

## Renda fixa

| ID | Controle | Bloqueante |
|---|---|---|
| C-30 | Valor nominal inicial + aquisições − amortizações/resgates/vencimentos = nominal final, conferido com o extrato. | Sim |
| C-31 | Principal devolvido não foi classificado como rendimento, e vice-versa (alerta por heurística: valor de "juros" igual a um múltiplo do nominal, etc.). | Não |
| C-32 | Títulos comprados com prêmio ou desconto identificados (para revisão do tratamento). | Não |
| C-33 | Juros corridos pagos no ano: total conferido com o extrato (ex.: "Accrued Interest Paid" YTD). | Não |

## Apuração

| ID | Controle | Bloqueante |
|---|---|---|
| C-40 | Soma por natureza = soma por bem = soma por mês = soma dos resultados por evento. | Sim |
| C-41 | Todo bem com evento no ano aparece na apuração por bem (substitui a lista digitada à mão da planilha). | Sim |
| C-42 | Prejuízo usado ≤ prejuízo disponível; saldo de prejuízo de um ano = saldo inicial do ano seguinte. | Sim |
| C-43 | Crédito de imposto estrangeiro ≤ imposto brasileiro do bem; todo crédito tem documento e aprovação. | Sim |
| C-44 | Informes fiscais (1099, 1042-S) × apuração do ano, por conta e por natureza, com explicação das diferenças. | Não |
| C-45 | Bens e Direitos de 31/12 do ano anterior = posição inicial do ano apurado. | Sim |

## Limite de materialidade

A diferença tolerada nos controles de valor é um parâmetro (D-09). Padrão sugerido: R$ 1,00 para totais em reais e US$ 0,01 para conciliações em moeda estrangeira, que é o que a planilha usa hoje.
