# 08 — Casos de teste

Dois níveis:

1. **Casos unitários**: exemplos pequenos, um por regra, que o motor de cálculo deve reproduzir exatamente.
2. **Caso de referência**: a planilha `Apuracao_2026_Organizada_27112026.xlsx` inteira, migrada e recalculada pelo sistema. Os totais devem bater com os da planilha, e toda diferença precisa ser explicada (por exemplo, pela correção de um defeito conhecido).

A planilha e os documentos reais **não** entram no repositório de código. O conjunto de teste deve ser anonimizado (P-03).

## Casos unitários

Cotações fictícias, salvo indicação. Alíquota 15%.

### CT-01 — Compra e venda total (RN-10, RN-11, RN-15)
- Compra de 100 ações a US$ 10,00 em 02/01. PTAX compra 5,0000 → custo R$ 5.000,00.
- Venda das 100 a US$ 12,00, liquidação 10/03. PTAX venda 5,5000 → R$ 6.600,00.
- **Esperado:** resultado R$ 1.600,00. (Em dólar o ganho seria US$ 200 × 5,50 = R$ 1.100,00; esse cálculo é **proibido** pela RN-10.)

### CT-02 — Venda com perda em dólar e ganho em reais (RN-10)
- Compra 100 a US$ 10,00, PTAX compra 4,0000 → R$ 4.000,00.
- Venda 100 a US$ 9,00, PTAX venda 5,0000 → R$ 4.500,00.
- **Esperado:** ganho de R$ 500,00, embora haja perda em dólar.

### CT-03 — Custo médio e venda parcial (RN-14, RN-16)
- Compra 100 a US$ 10 (PTAX 5,00 → R$ 5.000); compra 100 a US$ 12 (PTAX 5,50 → R$ 6.600). Custo médio R$ 58,00.
- Venda de 50 a US$ 13, PTAX venda 5,40 → R$ 3.510,00.
- **Esperado:** custo baixado R$ 2.900,00; resultado R$ 610,00; posição remanescente 150 ações, custo R$ 8.700,00.

### CT-04 — Ordem não pode mudar o resultado (RN-14)
- Mesmos eventos do CT-03 importados em ordem invertida.
- **Esperado:** resultado idêntico ao CT-03.

### CT-05 — Fundo de sweep com cota de US$ 1,00 (RN-23) — dados reais da planilha
- Aplicação de 1.731.569,52 cotas em 02/03/2026, PTAX compra 5,1995 → custo R$ 9.003.295,72.
- Resgate de 1.179.666,25 cotas em 05/03/2026, PTAX venda 5,2447 → R$ 6.186.995,58.
- **Esperado:** custo baixado R$ 6.133.674,67; resultado (variação cambial) R$ 53.320,91.

### CT-06 — Reinvestimento automático (RN-20)
- Juros de US$ 100,00 creditados e reaplicados em 15/05. PTAX venda 5,10, compra 5,09.
- **Esperado:** rendimento R$ 510,00; aquisição R$ 509,00 somada ao custo da aplicação.

### CT-07 — Juros corridos pela tese de custo (RN-17, D-01 = a)
- Compra de título: principal US$ 10.000, juros corridos pagos US$ 150, PTAX compra 5,00 → custo R$ 50.750,00.
- Cupom de US$ 300 recebido, PTAX venda 5,20.
- **Esperado:** rendimento do cupom R$ 1.560,00 integral; custo permanece R$ 50.750,00.
- **Variante D-01 = b:** rendimento do cupom R$ 1.560,00 − R$ 750,00 = R$ 810,00; custo R$ 50.000,00.

### CT-08 — Venda sem compra (RN-18)
- Venda de 10 ações de um ativo sem aquisição registrada.
- **Esperado:** cálculo do bem bloqueado; pendência `PENDENTE DE DOCUMENTAÇÃO`; nenhum custo zero assumido.

### CT-09 — Conta corrente não remunerada (RN-21)
- Depósito de US$ 10.000 (PTAX 5,00) e saque de US$ 10.000 (PTAX 5,50).
- **Esperado:** nenhum resultado; saldo aparece só em Bens e Direitos.

### CT-10 — Transferência entre contas do mesmo titular (RN-21)
- 100 ações com custo R$ 5.000 transferidas por ACAT da conta A para a B; depois vendidas na B.
- **Esperado:** a transferência não gera resultado; a venda usa o custo de R$ 5.000.

### CT-11 — Compensação de prejuízo (RN-28, RN-29) — dados reais da planilha
- Ano 2025: resultado −R$ 188.578,30 → prejuízo a compensar R$ 188.578,30; imposto zero.
- Ano 2026 (até 31/10): resultado R$ 432.181,09.
- **Esperado:** prejuízo compensado R$ 188.578,30; base R$ 243.602,79; imposto R$ 36.540,41 (truncado no total; ver D-08); prejuízo para 2027: zero.

### CT-12 — Crédito de imposto estrangeiro limitado ao bem (RN-27, D-07 = a)
- Bem A: resultado R$ 1.000, imposto pago no exterior R$ 200 (aprovado). Bem B: resultado R$ 2.000, sem imposto.
- **Esperado:** imposto de A = R$ 150; crédito admitido = R$ 150 (limitado); os R$ 50 restantes **não** são usados contra o bem B.

### CT-13 — Dia sem PTAX (RN-13)
- Dividendo creditado em 01/05 (feriado).
- **Esperado:** usa a PTAX de venda do último dia útil anterior; cotação marcada como substituta, com a data efetiva.

### CT-14 — Conferência do documento (C-01)
- JSON com total declarado "Sales/Redemptions" US$ 1.000 e lançamentos de venda somando US$ 900.
- **Esperado:** importação aceita com pendência bloqueante de divergência de US$ 100.

### CT-15 — Importação duplicada (RF-12)
- O mesmo JSON (mesmo hash do PDF) importado duas vezes.
- **Esperado:** segunda importação rejeitada.

## Caso de referência: planilha de 27/11/2026

Valores calculados pela planilha. Fonte: abas Resumo Apuração, Apuração IR Lei 14.754, Informes 2025 e Revisão 27-11-2026.

### Ano-calendário 2025

| Item | Valor |
|---|---|
| Resultado do ano | −R$ 188.578,30 |
| Imposto devido | R$ 0,00 |
| Prejuízo a compensar em 2026 | R$ 188.578,30 |
| Informe 1099 (conta BB Securities) – rendimentos | US$ 67.129,75 (bate com a apuração) |
| Informe 1099 – vendas de fundos | US$ 305.105,84 (bate) |
| Informe 1099 – resgates | Diferença de US$ 2.240.000,00 explicada (CD omitido pela corretora) |

### Ano-calendário 2026 (parcial, até 31/10/2026)

| Natureza | Resultado |
|---|---|
| Vendas e resgates – renda variável | R$ 72.695,20 |
| Vendas e resgates – renda fixa | −R$ 111.282,80 |
| Juros e cupons (inclui juros corridos recebidos) | R$ 288.543,82 |
| Dividendos de ações, preferenciais e REITs | R$ 110.839,80 |
| Dividendos dos fundos monetários | R$ 43.582,98 |
| Variação cambial dos resgates do fundo de sweep (2 contas) | R$ 27.802,10 |
| **Total** | **R$ 432.181,09** |
| Prejuízo de 2025 compensado | R$ 188.578,30 |
| Base de cálculo | R$ 243.602,79 |
| Imposto devido | R$ 36.540,41 (Resumo) / R$ 36.540,42 (por bem) |
| Imposto pago no exterior | R$ 0,00 (pendente) |
| Bens com resultado no ano | 73 |

### Conciliação de custódia em 31/10/2026

- Quantidade confere em todos os 68 ativos.
- Diferenças de custo conhecidas e explicadas: CME (−US$ 41,77) e META (−US$ 23,00), porque a instituição baixa lotes específicos e a apuração usa custo médio. O sistema deve reproduzir essas diferenças como "explicadas", não como erro.
- As diferenças de CAT (+US$ 40,44) e HD (+US$ 8,19) que aparecem na aba de conciliação vêm de um defeito da fórmula da planilha (ela recalcula o custo médio usando compras posteriores às vendas). **O sistema não deve reproduzi-las.**

### Diferenças esperadas ao migrar

Quando o sistema recalcular a planilha, estas diferenças são esperadas e devem ser documentadas na comparação:

1. Correção da dependência da ordem das linhas no custo médio (coluna U da aba Operações).
2. Unificação do escopo do custo médio (D-04), se o revisor escolher um critério diferente do atual para o fundo de sweep.
3. Regra única de arredondamento (D-08).
4. Cotações de 14/10 a 30/10/2026 substituídas pelas da API do BCB, se forem diferentes das copiadas de jornal.
