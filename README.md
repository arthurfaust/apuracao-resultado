# Apuração de aplicações financeiras no exterior — documentação

Software interno da Faust Consultoria para substituir a planilha de apuração da Lei nº 14.754/2023.

| Documento | Conteúdo |
|---|---|
| [01-visao-e-escopo.md](01-visao-e-escopo.md) | Problema, objetivo, usuários, fluxo, o que entra e o que fica fora. |
| [02-glossario-e-entidades.md](02-glossario-e-entidades.md) | Termos e modelo conceitual de dados. |
| [03-regras-de-negocio.md](03-regras-de-negocio.md) | Regras de cálculo e de tratamento (RN-01 a RN-35), com fundamento. |
| [04-requisitos.md](04-requisitos.md) | Requisitos funcionais (RF) e não funcionais (RNF). |
| [05-formato-de-importacao.md](05-formato-de-importacao.md) | Contrato do JSON gerado pela IA a partir dos PDFs. |
| [06-controles-e-conciliacoes.md](06-controles-e-conciliacoes.md) | Controles automáticos (C-xx) e quais bloqueiam o fechamento. |
| [07-decisoes-em-aberto.md](07-decisoes-em-aberto.md) | Teses configuráveis (D-xx) e pendências do projeto (P-xx). |
| [08-casos-de-teste.md](08-casos-de-teste.md) | Casos unitários e caso de referência da planilha. |

## Material de referência

- `Instruções para Atlas.docx`: roteiro do especialista, que o software substitui.
- `Lei 14.754_2023.pdf`, `IN RFB 2180_2024.pdf`: imagens escaneadas, sem texto (ver P-01).
- `Perguntas e respostas Lei 14.754-2023.pdf`: P&R da Receita.

## Estado

Rascunho de 10/12/2026. Nada foi implementado. Antes de implementar, é preciso decidir os itens de [07-decisoes-em-aberto.md](07-decisoes-em-aberto.md), principalmente D-01, D-04, D-08 e D-11.
