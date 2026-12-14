# 03 — Regras de negócio

Cada regra tem um código (RN-xx), o enunciado, o fundamento e, quando existe, a referência ao comportamento atual da planilha.

> **Sobre os fundamentos.** Os PDFs da Lei 14.754/2023 e da IN RFB 2.180/2024 na pasta `docs/` são imagens escaneadas, sem texto. Os artigos citados abaixo vêm do "Perguntas e Respostas" da Receita (que tem texto) e das notas da planilha. Antes da implementação, cada citação deve ser conferida no texto oficial (pendência P-01 em [07-decisoes-em-aberto.md](07-decisoes-em-aberto.md)).

Regras marcadas com **[configurável]** dependem de uma decisão listada em [07-decisoes-em-aberto.md](07-decisoes-em-aberto.md). O valor indicado é o padrão, igual ao da planilha atual.

---

## A. Princípios

**RN-01 — Dado original é imutável.** Lançamentos importados nunca são alterados. Toda correção é um novo registro (ajuste) com autor, data e justificativa, e o original continua visível.
*Fonte: Atlas, "Comportamento do agente".*

**RN-02 — Nada é presumido em silêncio.** Na falta de dado (custo, data, câmbio, classificação), o sistema não preenche valor. Ou o item fica pendente, ou o usuário registra uma **premissa** explícita (RN-31), que aparece na memória de cálculo.
*Fonte: Atlas.*

**RN-03 — Rastreabilidade.** Todo valor calculado deve poder ser seguido até a origem: documento → lançamento original → evento classificado → regra aplicada → cotação → resultado. Cada resultado guarda a regra (RN-xx) e o fundamento legal usados.
*Fonte: Atlas.*

## B. Classificação dos eventos

**RN-04 — Lista fechada de tipos de evento.** Todo lançamento precisa ser classificado em um destes tipos antes de entrar no cálculo:

| Grupo | Tipos | Efeito no cálculo |
|---|---|---|
| Aquisição | `compra`, `aplicacao`, `reinvestimento`, `juros_corridos_pagos` | Aumenta quantidade e custo. |
| Realização | `venda`, `resgate`, `vencimento`, `amortizacao`, `liquidacao` | Baixa custo; gera ganho ou perda. |
| Rendimento | `juros`, `cupom`, `dividendo`, `distribuicao`, `rendimento_fundo`, `juros_corridos_recebidos`, `premio` | Gera rendimento tributável. |
| Imposto | `imposto_retido`, `imposto_pago_exterior` | Candidato a crédito (RN-27). |
| Custo sem efeito fiscal | `taxa_administracao`, `taxa_custodia`, `despesa` | Não dedutível (RN-19). |
| Movimento de caixa/custódia | `deposito`, `retirada`, `transferencia_mesmo_titular`, `entrada_custodia`, `saida_custodia` | Sem efeito no resultado (RN-21). |
| Evento corporativo | `desdobramento`, `grupamento`, `spin_off`, `fusao_incorporacao`, `troca_identificador`, `devolucao_capital`, `outro_evento_corporativo` | RN-22. |
| Estorno | `estorno` | Anula um evento anterior identificado. |
| Fora do regime | `rendimento_pre_2024` | Não entra na apuração; serve só para histórico de custo. |

A planilha usa 13 rótulos sem padrão ("Juros" e "Rendimento de Aplicações", "Taxa" e "Despesa", "Retirada" e "Transferência"). Na migração, cada rótulo antigo deve ser mapeado para um tipo desta lista.
*Fonte: Atlas, item 3.*

**RN-05 — Classificação pela essência, não pela descrição.** Um valor descrito como "interest" pode ser juros, amortização de principal ou juros corridos. Regras automáticas sugerem o tipo (por descrição, ativo e documento), mas a sugestão só vira classificação definitiva com status `VALIDADO` ou depois de confirmada pelo usuário. Sugestões com baixa confiança ficam como `PENDENTE DE CLASSIFICAÇÃO`.
*Fonte: Atlas, itens 3 e 9.*

**RN-06 — Juros só tributam quando percebidos.** Juros acumulados, provisionados ou apenas demonstrados pela instituição ("accrued interest" de posição) não são rendimento. Só gera rendimento o crédito efetivo ou a disponibilização ao contribuinte.
*Fonte: Lei 14.754, art. 2º (regime de caixa); Atlas.*

## C. Datas e período

**RN-07 — Regime de caixa.** A data fiscal de um evento é:
- rendimentos: data do crédito/pagamento;
- realizações: data da liquidação;
- aquisições: data da compra **[configurável — D-02: data da operação (padrão) ou data da liquidação]**.

O ano-calendário vai de 1º/1 a 31/12 pela data fiscal.
*Fonte: Lei 14.754, art. 2º; IN 2.180, art. 10; P&R item 20.*

**RN-08 — Datas separadas.** O sistema guarda separadamente data da operação, data da liquidação e data fiscal. A data fiscal é derivada pela RN-07 e pode ser alterada manualmente só com justificativa.
*Fonte: Atlas, item 4.*

**RN-09 — Apuração parcial.** Uma apuração pode ter data de corte anterior a 31/12 (ex.: "2026 até 31/10"). Os relatórios devem mostrar a data de corte de forma visível.

## D. Conversão cambial

**RN-10 — Tudo em reais, evento a evento.** Cada valor em moeda estrangeira é convertido para reais na data do próprio evento. É proibido apurar o ganho em dólar e converter só o resultado.
*Fonte: Lei 14.754, art. 3º, II; IN 2.180, art. 9º, II; P&R item 21.*

**RN-11 — Qual cotação usar.**

| Evento | Cotação | Data |
|---|---|---|
| Aquisições, aplicações, reinvestimentos, juros corridos pagos | PTAX **compra** | data fiscal da aquisição (RN-07) |
| Realizações, rendimentos, juros corridos recebidos | PTAX **venda** | data da liquidação/crédito |
| Imposto pago no exterior | PTAX **compra** | data do pagamento |

*Fonte: P&R item 21; IN 2.180, arts. 12, § 3º, e 57 (conforme planilha).*

**RN-12 — Fonte da cotação.** A cotação vem da API PTAX do Banco Central. Cotação digitada à mão é permitida, mas fica marcada como `manual` e gera pendência `PENDENTE DE VALIDAÇÃO` até ser conferida. (A planilha atual tem cotações de out/2026 copiadas de jornal.)

**RN-13 — Dia sem PTAX.** Em data sem cotação (fim de semana, feriado), usa-se a PTAX do último dia útil anterior. A cotação fica marcada como `substituta`, com a data efetiva registrada. **[configurável — D-03]**

## E. Custo e resultado

**RN-14 — Custo médio ponderado em reais.** O custo fiscal da posição é a soma das aquisições em R$. A cada realização, o custo baixado é: `quantidade realizada × custo médio em R$ no momento da realização`. O custo médio é recalculado após cada aquisição.
- **Escopo do custo médio [configurável — D-04]:** por ativo e titular, juntando todas as contas (padrão para ações e títulos na planilha), ou por ativo e conta (usado hoje para o SWGXX). O sistema deve adotar um único critério por apuração.
- **Ordem do cálculo:** estritamente cronológica pela data fiscal. No mesmo dia, aquisições antes de realizações **[configurável — D-05]**. O resultado não pode depender da ordem em que os lançamentos foram digitados ou importados (defeito atual da coluna U da planilha).

**RN-15 — Resultado de realização.** `resultado = valor recebido em R$ (PTAX venda da liquidação) − custo baixado em R$`. O valor recebido é o bruto da realização, sem os juros corridos recebidos, que são tratados pela RN-17.
*Fonte: P&R item 21.*

**RN-16 — Baixa parcial.** Em venda, resgate ou amortização parcial, baixa-se só o custo proporcional. Para renda fixa, a proporção é a do valor nominal realizado sobre o nominal em carteira. O custo da parte remanescente é preservado.
*Fonte: Atlas, itens 6 e 8.*

**RN-17 — Juros corridos.**
- **Pagos na compra [configurável — D-01]:** padrão "tese de custo": somam ao custo do título e só reduzem o resultado na venda ou no vencimento. Alternativa: abater do primeiro cupom recebido do mesmo título.
- **Recebidos na venda:** são rendimento tributável na data da liquidação.

**RN-18 — Realização sem custo.** Uma realização sem aquisição correspondente (ou com quantidade maior que a posição) **bloqueia** o cálculo daquele bem e gera pendência `PENDENTE DE DOCUMENTAÇÃO`. O sistema não assume custo zero. Só uma premissa explícita (RN-31) libera o cálculo.

**RN-19 — Taxas e despesas.** Taxas de administração, advisory e custódia não reduzem o resultado. Corretagem e taxas de transação na compra e na venda **[configurável — D-06]**: padrão atual é desconsiderar.
*Fonte: IN 2.180, art. 10 (conforme planilha).*

**RN-20 — Reinvestimento automático.** Quando um rendimento é creditado e reaplicado automaticamente (juros de CD capitalizados, juros de poupança, dividendo de fundo monetário reinvestido), geram-se dois eventos na mesma data: rendimento (PTAX venda) e aquisição do mesmo valor (PTAX compra), que passa a compor o custo.
*Planilha: CD 3500004948, BofA 6976, SWGXX.*

## F. Situações específicas

**RN-21 — Movimentos sem efeito fiscal.**
- Transferência entre contas do mesmo titular (ACAT, journal) não é realização: quantidade e custo histórico acompanham o ativo.
- Depósito e retirada de caixa não geram resultado.
- **Conta corrente não remunerada:** a variação cambial é isenta, inclusive em saque ou uso de cartão. O sistema só registra o saldo para Bens e Direitos.
*Fonte: Lei 14.754, art. 2º, § 3º; IN 2.180, art. 3º; P&R item 16.*

**RN-22 — Eventos corporativos.**
- Desdobramento/grupamento: altera a quantidade, mantém o custo total.
- Troca de ticker/CUSIP/ISIN: mantém o histórico, ligando o identificador antigo ao novo.
- Spin-off, fusão, incorporação, devolução de capital: na versão 1, exigem tratamento manual (alocação do custo entre ativos) e ficam como `REVISÃO HUMANA NECESSÁRIA` até isso ser feito.
*Fonte: Atlas, item 11.*

**RN-23 — Fundo monetário / sweep.** Cada aplicação automática é aquisição de cotas (PTAX compra); cada resgate é realização com baixa pelo custo médio. Mesmo com cota fixa em US$ 1,00, o resgate gera resultado de variação cambial. Os dividendos do fundo são rendimento (RN-20 se reinvestidos).
*Fonte: IN 2.180, art. 9º (conforme planilha).*

**RN-24 — Depósito remunerado é aplicação financeira.** Poupança e contas remuneradas seguem RN-14 a RN-16: juros são rendimento; cada retirada é resgate com variação cambial sobre o custo médio. A classificação da conta (remunerada ou não) é obrigatória no cadastro.

**RN-25 — Conta conjunta.** Os valores de uma conta conjunta são atribuídos ao cliente pelo percentual de participação cadastrado. Na falta de documento, o percentual é uma premissa (RN-31).

## G. Apuração anual e imposto

**RN-26 — Resultado anual por bem.** Para cada bem: `resultado do ano = Σ rendimentos + Σ resultados de realização` com data fiscal no ano. O resultado total é a soma dos bens, e o sistema também o apresenta separado por natureza (renda fixa, renda variável, fundos, outras) e por mês.
*Fonte: Lei 14.754, art. 2º; Atlas, "Resumo anual".*

**RN-27 — Imposto pago no exterior.**
- Só é crédito se houver tratado ou reciprocidade com o país de origem do rendimento (ex.: EUA por reciprocidade).
- É vinculado ao bem: não pode ser usado contra o imposto de outro bem, nem contra outros rendimentos da declaração.
- Limite: o imposto brasileiro sobre o resultado daquele bem.
- Não entra se for restituível no exterior.
- Conversão: PTAX compra da data do pagamento (RN-11).
- **Nunca é aplicado automaticamente:** exige documento e aprovação do revisor.

Método da planilha (para conferir): `base do bem após crédito = máx(0, resultado do bem − imposto pago / alíquota)`. A conferência exata do limite (IRPF com e sem o rendimento, após compensação de prejuízo) é a decisão D-07.
*Fonte: Lei 14.754, art. 4º; IN 2.180, art. 12, §§ 1º a 4º; P&R item 23.*

**RN-28 — Compensação de perdas.**
- Perdas de um bem compensam ganhos de outros bens no mesmo ano.
- Saldo anual negativo vira prejuízo a compensar nos anos seguintes, sem prazo (a confirmar no texto oficial).
- O sistema controla, por ano de origem: perda gerada, usada e remanescente.
- Só conta perda **realizada**. Desvalorização de mercado nunca é perda fiscal.
*Fonte: IN 2.180, art. 11, §§ 2º e 3º; P&R item 45.*

**RN-29 — Cálculo do imposto.**
1. Base = máx(0, resultado do ano − prejuízo de anos anteriores compensado).
2. Imposto devido = base × 15%.
3. Imposto a pagar = máx(0, imposto devido − crédito externo aprovado).
4. Prejuízo para o ano seguinte = saldo não compensado + resultado negativo do ano.

Arredondamento **[configurável — D-08]**: padrão truncar em 2 casas, como a planilha. Hoje a planilha dá R$ 36.540,41 no Resumo e R$ 36.540,42 na apuração por bem; o sistema deve ter **uma única** regra.
*Fonte: Lei 14.754, art. 2º, § 1º.*

## H. Qualidade e fechamento

**RN-30 — Status de validação.** Todo evento, bem e pendência tem um destes status:
`VALIDADO`, `VALIDADO COM RESSALVA`, `PENDENTE DE DOCUMENTAÇÃO`, `PENDENTE DE CLASSIFICAÇÃO`, `PENDENTE DE VALIDAÇÃO`, `DIVERGÊNCIA IDENTIFICADA`, `REVISÃO HUMANA NECESSÁRIA`.
*Fonte: Atlas.*

**RN-31 — Premissas.** Uma premissa tem descrição, valor, alcance, autor, data e o documento que a substituirá. Todo resultado que depende de premissa sai com status no máximo `VALIDADO COM RESSALVA`, e a premissa aparece na memória de cálculo.

**RN-32 — Fechamento.** Uma apuração só pode ser fechada por um revisor e quando:
- todos os controles automáticos ([06-controles-e-conciliacoes.md](06-controles-e-conciliacoes.md)) estão OK ou com divergência justificada;
- não há evento `PENDENTE DE CLASSIFICAÇÃO`;
- não há divergência material sem explicação (limite de materialidade: D-09);
- todas as teses configuráveis usadas foram confirmadas pelo revisor.

Apuração fechada não muda. Mudanças exigem reabertura registrada, que gera nova versão.

**RN-33 — Reprodutibilidade.** Os mesmos documentos, com as mesmas classificações, premissas, teses e versão das regras, devem produzir exatamente o mesmo resultado. Valores monetários usam aritmética decimal (nunca ponto flutuante binário).

**RN-34 — Divergência entre fontes.** Quando dois documentos discordam (ex.: informe 1099 × extratos), o sistema não escolhe um automaticamente: registra a divergência, mostra os dois valores e exige explicação. (Exemplo na planilha: CD de US$ 2,24 milhões omitido do 1099-B de 2025.)
*Fonte: Atlas, item 14.*

**RN-35 — Bens e Direitos.** Situação em 31/12 = custo fiscal remanescente em R$ (não o valor de mercado). Aplicações abertas e encerradas no mesmo ano aparecem com situação zero, para que o resultado conste no demonstrativo. Contas correntes entram pelo saldo.
*Planilha: aba Bens e Direitos.*
