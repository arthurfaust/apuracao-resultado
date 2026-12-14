# 01 — Visão e escopo

## Problema

Hoje a apuração do imposto sobre aplicações financeiras no exterior (Lei nº 14.754/2023) é feita numa planilha Excel com 17 abas, cerca de 650 lançamentos e 15,6 mil fórmulas. A planilha funciona, mas:

- depende de digitação manual de lançamentos, cotações PTAX e da lista de ativos;
- o cálculo do custo médio depende da ordem das linhas;
- critérios diferentes convivem no mesmo cálculo (custo médio global para ações, por conta para o fundo de sweep);
- as premissas e decisões tributárias ficam espalhadas em notas de rodapé;
- cada cliente exige uma planilha nova, montada à mão.

O documento "Instruções para Atlas" (pasta `docs/`) descreve como um especialista deve conduzir a apuração. O software substitui esse roteiro: o que ali é instrução vira regra implementada, controle automático ou etapa de revisão.

## Objetivo

Um sistema interno da Faust Consultoria que, a partir dos extratos e informes das instituições financeiras no exterior, produza para cada cliente e ano-calendário:

1. o resultado tributável em reais, por bem e por natureza;
2. o controle de perdas a compensar entre anos;
3. o imposto devido e o crédito de imposto pago no exterior;
4. a posição de Bens e Direitos em 31/12;
5. a memória de cálculo completa e rastreável até o documento de origem;
6. a lista de pendências, divergências e pontos que exigem revisão humana.

O resultado precisa ser **correto, rastreável, conciliado, documentado, reprodutível e fundamentado na legislação** (os seis atributos do roteiro Atlas).

## Usuários

Somente a equipe da Faust. Não há acesso do cliente final.

| Papel | O que faz |
|---|---|
| Preparador | Importa documentos, classifica lançamentos, resolve pendências, roda a apuração. |
| Revisor (responsável tributário) | Decide as teses em aberto, aprova premissas, valida e fecha a apuração. |
| Administrador | Mantém cadastros gerais (tabela de tipos, cotações, parâmetros legais). |

Uma mesma pessoa pode ter mais de um papel. O fechamento de uma apuração exige o papel de revisor.

## Fluxo de trabalho

```
PDF do cliente ──(anonimização + IA externa)──> JSON estruturado
        │
        ▼
Importação ─> validação do JSON ─> conciliação do documento (saldos e totais)
        │
        ▼
Classificação dos lançamentos (regras automáticas + confirmação humana)
        │
        ▼
Motor de cálculo (cotação, custo médio, resultado por evento)
        │
        ▼
Apuração anual (por bem, compensação de perdas, imposto, crédito externo)
        │
        ▼
Controles de qualidade ─> pendências / divergências ─> revisão ─> fechamento
        │
        ▼
Relatórios: memória de cálculo, resumo anual, Bens e Direitos, pendências
```

A extração de PDF para JSON **fica fora do sistema**: é feita por uma IA externa sobre PDFs já anonimizados. O sistema recebe o JSON e trata o conteúdo como dado não confiável até ser validado e conciliado (ver [05-formato-de-importacao.md](05-formato-de-importacao.md)).

## Dentro do escopo (versão 1)

- Pessoa física residente fiscal no Brasil, aplicações mantidas diretamente (sem entidade controlada).
- Ano-calendário a partir de 2024 (regime da Lei 14.754). Histórico anterior entra apenas para formar custo.
- Renda variável: ações, ETFs, REITs, ações preferenciais.
- Renda fixa: bonds, T-Bills/Notes/Bonds, CDs, depósitos remunerados (savings).
- Fundos: fundos offshore e fundos monetários / sweep.
- Contas correntes não remuneradas (apenas para Bens e Direitos e para confirmar a isenção cambial).
- Moeda estrangeira inicial: dólar americano. O modelo deve aceitar outras moedas.
- Imposto pago no exterior, com aprovação humana obrigatória.
- Vários clientes, várias instituições e várias contas por cliente.

## Fora do escopo (versão 1)

- Leitura de PDF e extração (feita fora do sistema).
- Entidades controladas no exterior (offshores), regime de transparência fiscal e trusts.
- Atualização opcional de valor de bens (art. 14 da Lei 14.754).
- Ativos virtuais (decisão em aberto, ver D-10).
- Retificadoras de anos anteriores a 2024 (regime antigo).
- Geração do arquivo da DIRPF. O sistema entrega os valores; o preenchimento é feito no programa da Receita.
- Doações, ITCMD e outras fichas da DIRPF.
- Acesso do cliente.

## Restrições

- A plataforma (web, desktop) ainda não foi definida. Os documentos são independentes de plataforma.
- Os dados são financeiros e pessoais (LGPD), mesmo com PDFs anonimizados: o JSON ainda traz valores, contas e datas.
- A planilha atual é o caso de referência para validar o sistema ([08-casos-de-teste.md](08-casos-de-teste.md)).
