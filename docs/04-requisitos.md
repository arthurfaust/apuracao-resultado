# 04 — Requisitos

Prioridade: **M** = obrigatório na versão 1; **D** = desejável na versão 1; **F** = futuro.

## Requisitos funcionais

### Cadastros

| ID | Requisito | Prio |
|---|---|---|
| RF-01 | Cadastrar clientes (contribuintes) com identificação interna, que pode ser um pseudônimo. | M |
| RF-02 | Cadastrar instituições e contas, com tipo de conta (remunerada ou não), moeda, titulares e percentual de participação. | M |
| RF-03 | Manter cadastro de ativos com identificadores (ticker, CUSIP, ISIN, descrição), classe, país de origem e dados de renda fixa. | M |
| RF-04 | Ligar identificadores antigos e novos de um mesmo ativo (troca de ticker/CUSIP/ISIN). | D |
| RF-05 | Sugerir automaticamente o ativo correspondente a um lançamento importado (por CUSIP, ISIN, ticker ou descrição) e pedir confirmação quando houver dúvida. | M |

### Importação

| ID | Requisito | Prio |
|---|---|---|
| RF-10 | Importar arquivos JSON no formato de [05-formato-de-importacao.md](05-formato-de-importacao.md), um ou vários de uma vez. | M |
| RF-11 | Validar o formato e rejeitar arquivos inválidos com mensagem clara do problema. | M |
| RF-12 | Impedir importação duplicada do mesmo documento (hash do PDF de origem). | M |
| RF-13 | Conciliar cada documento importado (totais e saldos declarados × lançamentos) e gerar pendência se não bater. | M |
| RF-14 | Mostrar lado a lado o lançamento original (texto e página) e a classificação. | M |
| RF-15 | Importar lançamentos históricos da planilha atual (migração), mapeando os rótulos antigos para a lista de tipos. | M |
| RF-16 | Permitir lançamento manual com indicação do documento de suporte. | M |

### Classificação

| ID | Requisito | Prio |
|---|---|---|
| RF-20 | Classificar cada lançamento em um tipo da lista fechada (RN-04), com sugestão automática e confirmação humana. | M |
| RF-21 | Permitir regras de classificação reutilizáveis (ex.: "descrição contém 'Sweep Activity – Redeemed' → resgate do fundo monetário"). | D |
| RF-22 | Dividir um lançamento em vários eventos (ex.: pagamento com parte principal e parte juros) e juntar lançamentos num evento. | M |
| RF-23 | Gerar automaticamente o par rendimento + reaplicação para reinvestimentos (RN-20). | M |
| RF-24 | Registrar estornos ligados ao evento estornado. | M |
| RF-25 | Classificar em lote (vários lançamentos de uma vez). | D |

### Cotações

| ID | Requisito | Prio |
|---|---|---|
| RF-30 | Buscar PTAX de compra e venda na API do Banco Central para todas as datas e moedas necessárias. | M |
| RF-31 | Armazenar as cotações localmente com fonte e data de consulta. | M |
| RF-32 | Aplicar a regra de dia sem PTAX (RN-13) e marcar a cotação como substituta. | M |
| RF-33 | Permitir cotação manual, marcada e pendente de validação (RN-12). | M |

### Cálculo e apuração

| ID | Requisito | Prio |
|---|---|---|
| RF-40 | Calcular, para cada evento, a cotação, o valor em R$, o custo baixado e o resultado, conforme RN-10 a RN-25. | M |
| RF-41 | Manter a posição por bem (quantidade, nominal, custo em moeda estrangeira e em R$) em qualquer data. | M |
| RF-42 | Criar uma apuração por cliente e ano-calendário, com data de corte (apuração parcial). | M |
| RF-43 | Escolher, por apuração, as teses e parâmetros configuráveis ([07-decisoes-em-aberto.md](07-decisoes-em-aberto.md)), com registro de quem decidiu. | M |
| RF-44 | Apurar o resultado anual por bem, por natureza e por mês (RN-26). | M |
| RF-45 | Controlar o prejuízo a compensar entre anos, por ano de origem (RN-28). | M |
| RF-46 | Calcular o imposto devido e o imposto a pagar (RN-29). | M |
| RF-47 | Registrar imposto pago no exterior por bem, com documento e aprovação; calcular o crédito admissível (RN-27). | M |
| RF-48 | Simular o efeito de uma tese alternativa sem alterar a apuração (ex.: juros corridos como custo × abatidos do cupom). | D |
| RF-49 | Recalcular tudo automaticamente quando um evento, cotação ou tese mudar, em apuração não fechada. | M |

### Controles, pendências e revisão

| ID | Requisito | Prio |
|---|---|---|
| RF-50 | Executar os controles de [06-controles-e-conciliacoes.md](06-controles-e-conciliacoes.md) e mostrar o resultado de cada um. | M |
| RF-51 | Conciliar a posição calculada com a posição do extrato em datas escolhidas (quantidade e custo). | M |
| RF-52 | Conciliar os informes fiscais (1099, 1042-S) com a apuração e registrar a explicação de diferenças. | M |
| RF-53 | Gerenciar pendências e divergências: criar, atribuir, comentar, mudar status, vincular a eventos/bens/documentos. Algumas são geradas automaticamente pelos controles. | M |
| RF-54 | Registrar premissas (RN-31) e mostrar onde cada uma é usada. | M |
| RF-55 | Fluxo de estados da apuração: rascunho → em revisão → fechada → reaberta (RN-32). | M |
| RF-56 | Comparar duas versões de uma apuração e mostrar a "ponte" do resultado (o que mudou e quanto). | D |

### Relatórios

| ID | Requisito | Prio |
|---|---|---|
| RF-60 | Memória de cálculo por evento, com os campos do roteiro Atlas (instituição, conta, ativo, tipo, datas, quantidade, moeda, valor, cotação, valor em R$, custo, resultado, imposto exterior, base legal, observações, status). | M |
| RF-61 | Resumo anual: juros, cupons, dividendos, outras distribuições, ganhos, perdas, perdas compensadas, perdas a compensar, resultado líquido, imposto, crédito externo, posição e custo final, pendências. Separado por renda fixa, renda variável, fundos e outras. | M |
| RF-62 | Quadro para a DIRPF: Bens e Direitos em 31/12 (ano anterior e atual) e demonstrativo das aplicações financeiras por bem. | M |
| RF-63 | Relatório de pendências e premissas. | M |
| RF-64 | Exportar relatórios para Excel e PDF. | M |
| RF-65 | Rastreio clicável de qualquer valor até o lançamento original e o documento. | D |

### Acesso

| ID | Requisito | Prio |
|---|---|---|
| RF-70 | Login individual para cada membro da equipe. | M |
| RF-71 | Papéis preparador, revisor e administrador (ver [01-visao-e-escopo.md](01-visao-e-escopo.md)). | M |
| RF-72 | Registro de auditoria de toda alteração (quem, quando, o quê, antes e depois). | M |

## Requisitos não funcionais

| ID | Requisito |
|---|---|
| RNF-01 | **Precisão:** valores monetários em aritmética decimal; cotações com 4 casas; arredondamento só onde a regra manda (D-08). |
| RNF-02 | **Reprodutibilidade:** mesmo insumo + mesmas teses + mesma versão das regras = mesmo resultado (RN-33). A versão das regras de cálculo fica gravada em cada apuração. |
| RNF-03 | **Testabilidade:** o motor de cálculo é separado da interface e coberto por testes automáticos, incluindo o caso de referência da planilha ([08-casos-de-teste.md](08-casos-de-teste.md)). |
| RNF-04 | **Segurança e LGPD:** dados criptografados em repouso e em trânsito; acesso só da equipe; backup; política de retenção e exclusão por cliente. Documentos de clientes nunca entram no repositório de código. |
| RNF-05 | **Desempenho:** recalcular uma apuração com até 5 mil eventos em poucos segundos. |
| RNF-06 | **Usabilidade:** interface em português; formatos brasileiros (R$, dd/mm/aaaa, vírgula decimal). |
| RNF-07 | **Atualização legal:** alíquota, regras de cotação e demais parâmetros legais ficam em configuração versionada por ano-calendário, não fixos no código. |
| RNF-08 | **Plataforma:** a definir (D-11). Os requisitos acima não dependem da escolha. |
