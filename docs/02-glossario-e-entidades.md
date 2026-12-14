# 02 — Glossário e entidades

## Glossário

| Termo | Significado no sistema |
|---|---|
| **Aplicação financeira** | Ativo mantido no exterior sujeito à Lei 14.754 (art. 3º): título, ação, fundo, depósito remunerado etc. |
| **Bem** | Unidade de apuração e de declaração: um ativo de um titular. Corresponde a uma linha da ficha Bens e Direitos e do demonstrativo de aplicações financeiras. |
| **Evento / lançamento** | Movimento que aparece num documento: compra, venda, juros, dividendo, transferência etc. |
| **Data da operação** | Data da negociação (trade date). |
| **Data da liquidação** | Data em que o dinheiro ou o ativo efetivamente troca de mãos (settlement date). |
| **Data fiscal** | Data usada para fins tributários. Em regra, é a data da liquidação ou do crédito (regime de caixa). |
| **PTAX** | Taxa de câmbio oficial divulgada pelo Banco Central do Brasil, com cotação de compra e de venda. |
| **Custo fiscal** | Custo de aquisição em reais, convertido pela PTAX de compra da data da aquisição. |
| **Custo médio** | Custo fiscal total da posição dividido pela quantidade em carteira. |
| **Custo baixado** | Parcela do custo fiscal atribuída à quantidade realizada numa venda ou resgate. |
| **Realização** | Venda, resgate, vencimento, amortização ou liquidação: evento que gera ganho ou perda. |
| **Rendimento** | Juros, cupom, dividendo, distribuição ou outra remuneração efetivamente recebida. |
| **Resultado** | Rendimento + (valor de realização − custo baixado), em reais. Pode ser positivo (ganho) ou negativo (perda). |
| **Juros corridos pagos** | Juros acumulados pagos ao vendedor na compra de um título fora da data de cupom (accrued interest paid). |
| **Juros corridos recebidos** | Juros acumulados recebidos do comprador na venda de um título. |
| **Sweep** | Fundo monetário que aplica e resgata automaticamente o saldo de caixa da conta (ex.: SWGXX). |
| **Prejuízo a compensar** | Saldo negativo de resultado de anos anteriores, utilizável contra resultados positivos futuros. |
| **Crédito de imposto estrangeiro** | Imposto pago no exterior sobre um rendimento, que pode ser deduzido do imposto brasileiro sobre esse mesmo rendimento. |
| **Premissa** | Valor ou critério adotado na falta de documento, registrado explicitamente, com autor e data. |
| **Tese** | Critério tributário escolhido entre interpretações possíveis (ex.: juros corridos como custo). |
| **Pendência** | Item que impede ou ressalva o fechamento da apuração. |

## Entidades

Modelo conceitual. Nomes de campos são indicativos; o modelo físico será definido na implementação.

### Cliente (Contribuinte)
Identificador interno, nome ou apelido (pode ser pseudônimo), residência fiscal declarada, observações. Um cliente tem várias **apurações** e várias **contas**.

### Instituição
Nome, país, tipo (corretora, banco, custodiante).

### Conta
Instituição, identificador (pode ser mascarado), moeda, tipo (`corretagem`, `conta_corrente_nao_remunerada`, `deposito_remunerado`, `cd`, `outro`), titulares com **percentual de participação** (conta conjunta), data de abertura e de encerramento.

### Ativo
Identificadores (ticker, CUSIP, ISIN, descrição normalizada, emissor), classe (`renda_fixa`, `renda_variavel`, `fundo`, `fundo_monetario`, `deposito`, `outro`), tipo de instrumento, moeda, país de origem do rendimento, e, para renda fixa: valor nominal, taxa/cupom, periodicidade, data de emissão e de vencimento.
Um ativo pode ter **histórico de identificadores** (troca de ticker, CUSIP ou ISIN, fusão).

### Documento-fonte
Cada JSON importado. Tipo (extrato mensal, informe 1099, 1042-S, histórico de transações, nota de corretagem), instituição, conta, período, hash do PDF de origem, hash do JSON, data de importação, quem importou, versão do extrator. **Imutável** depois de importado.

### Lançamento original
Linha do documento-fonte exatamente como extraída: descrição original, datas, valores, quantidade, moeda, página/trecho. **Nunca é alterado.**

### Evento classificado
Interpretação de um ou mais lançamentos originais: tipo de evento (lista fechada, ver [03-regras-de-negocio.md](03-regras-de-negocio.md), RN-04), ativo, conta, data da operação, data da liquidação, data fiscal, quantidade, valor bruto, imposto retido, taxas, status de validação, quem classificou e com base em qual regra. Um ajuste manual gera um novo evento classificado com justificativa; o anterior fica no histórico.

### Cotação
Moeda, data, compra, venda, fonte (`BCB_API`, `manual`), indicador `substituta` (quando a data não tem PTAX e se usa a do último dia útil anterior) e a data efetiva da cotação usada.

### Posição (calculada)
Por bem e data: quantidade, valor nominal (renda fixa), custo em moeda estrangeira, custo fiscal em R$, custo médio.

### Resultado de evento (calculado)
Por evento: cotação usada, valor em R$, custo baixado, resultado, regra aplicada e fundamento legal.

### Apuração
Cliente, ano-calendário, data de corte (permite apuração parcial), parâmetros e teses escolhidas (ver [07-decisoes-em-aberto.md](07-decisoes-em-aberto.md)), versão das regras de cálculo, estado (`rascunho`, `em_revisao`, `fechada`, `reaberta`), resultados por bem e totais.

### Prejuízo a compensar
Ano de origem, valor gerado, valor usado por ano, saldo.

### Imposto pago no exterior
Bem, país, natureza do imposto, valor em moeda estrangeira, data do pagamento, cotação, valor em R$, se é restituível, documento comprobatório, aprovação do revisor.

### Premissa
Descrição, valor adotado, alcance (cliente, conta, bem, evento), autor, data, documento que a substituirá.

### Pendência / Divergência
Código, assunto, situação, próximo passo, impacto estimado, status (ver RN-30), se bloqueia o fechamento, vínculo com eventos, bens ou documentos.

### Registro de auditoria
Quem fez o quê, quando, sobre qual entidade, com valores anteriores e novos.
