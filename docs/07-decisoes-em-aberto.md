# 07 — Decisões em aberto

Dois tipos de item:

- **Decisões (D-xx):** escolhas de critério tributário ou de produto. As tributárias viram parâmetros configuráveis por apuração; o "padrão" é o comportamento atual da planilha.
- **Pendências do projeto (P-xx):** coisas que faltam para concluir a documentação.

## Decisões tributárias (configuráveis por apuração)

| ID | Decisão | Opções | Padrão (planilha) | Impacto conhecido | Quem decide |
|---|---|---|---|---|---|
| D-01 | Juros corridos pagos na compra de títulos | (a) somar ao custo ("tese de custo"); (b) abater do primeiro cupom recebido | (a) | Até ≈ R$ 10,8 mil de imposto em 2026 (diferimento). Nenhuma das duas está expressa na lei ou na IN. | Revisor |
| D-02 | Data de conversão do custo de aquisição | (a) data da operação; (b) data da liquidação | (a) | Pequeno, mas afeta todas as compras. A planilha registra o ponto como pendente. | Revisor |
| D-03 | Dia sem PTAX | (a) último dia útil anterior; (b) outra regra oficial, se houver | (a) | 5 lançamentos na planilha de 2026. | Revisor |
| D-04 | Escopo do custo médio | (a) por ativo e titular, todas as contas; (b) por ativo e conta | (a) para ações e títulos; (b) para o SWGXX | Diferenças de centavos a dólares por ativo; precisa de critério único. | Revisor |
| D-05 | Ordem no mesmo dia | (a) aquisições antes de realizações; (b) ordem do extrato | (a) | Só quando há compra e venda do mesmo ativo no mesmo dia. | Revisor |
| D-06 | Corretagem e taxas de transação | (a) desconsiderar; (b) somar ao custo / abater da venda | (a) | Pequeno. | Revisor |
| D-07 | Limite do crédito de imposto estrangeiro | (a) por bem, como na planilha: `máx(0, resultado − imposto/alíquota)`; (b) cálculo do IRPF com e sem o rendimento, após compensação de prejuízo | (a), indicado como "teto indicativo" | Depende da questão de residência fiscal (D-12). | Revisor |
| D-08 | Arredondamento do imposto | (a) truncar em 2 casas no total; (b) truncar por bem e somar | Misto (diferença de R$ 0,01 entre abas) | Centavos, mas precisa ser uma regra só. | Revisor |
| D-09 | Limite de materialidade dos controles | valores em R$ e US$ | R$ 1,00 / US$ 0,01 | — | Revisor |
| D-10 | Ativos virtuais | (a) fora da versão 1; (b) incluir como aplicação financeira | (a) | — | Faust |
| D-12 | Residência fiscal e dupla residência | Tratamento quando o cliente também declara nos EUA | Premissa de dupla residência, crédito zerado até haver documentos | Pode alterar todo o imposto do ano. É caso a caso, mas o sistema deve permitir registrar a premissa e bloquear crédito circular (art. 12, § 4º). | Revisor |
| D-13 | Prazo para compensação de prejuízo | (a) sem prazo; (b) outro, se o texto oficial disser | (a) | — | Conferir no texto oficial (P-01) |

## Decisões de produto

| ID | Decisão | Situação |
|---|---|---|
| D-11 | Plataforma (web, desktop, local ou na nuvem) | Em aberto. Pontos a pesar: dados sensíveis (LGPD), número de usuários, necessidade de acesso remoto, quem mantém a infraestrutura. |
| D-14 | Hospedagem dos dados | Depende de D-11. |
| D-15 | Migração da planilha atual | Sugerido: importar os lançamentos da aba Operações e das abas de memória (SWGXX, CD, BofA) como caso de referência e para não perder o histórico de custo. |
| D-16 | Quem roda a IA extratora e onde fica o prompt | O prompt deve ser versionado junto com o software (ver [05-formato-de-importacao.md](05-formato-de-importacao.md)). |

## Pendências do projeto

| ID | Pendência | Próximo passo |
|---|---|---|
| P-01 | Os PDFs da Lei 14.754 e da IN 2.180 em `docs/` são imagens sem texto; as citações de artigos foram tiradas do P&R e das notas da planilha. | Obter o texto oficial (Planalto e site da Receita) e conferir cada fundamento das RN. |
| P-02 | Verificar se houve alteração normativa ou novo P&R para o ano-calendário 2026. | Pesquisa na Receita antes de fechar as regras. |
| P-03 | Montar o conjunto de dados de teste anonimizado a partir da planilha. | Ver [08-casos-de-teste.md](08-casos-de-teste.md). |
| P-04 | Definir o prompt da IA extratora e testá-lo com um extrato de cada instituição (Schwab, BB Securities, BB Americas, Bank of America). | Depois de aprovado o formato JSON. |
| P-05 | Repositório git próprio para o projeto (hoje a pasta está dentro de um repositório maior) e `.gitignore` que exclua documentos e dados de clientes. | Antes da primeira linha de código. |
