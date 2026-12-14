# 05 — Formato de importação (JSON)

Os PDFs dos clientes são anonimizados e convertidos em JSON por uma IA **fora do sistema**. Este documento define o contrato desse JSON. Ele serve para duas coisas: é a especificação que o sistema valida na importação, e é a instrução que deve ser dada à IA extratora.

## Princípios

1. **A IA transcreve; não apura.** O JSON traz o que está no documento. Cotação, custo, resultado e tratamento tributário são calculados pelo sistema, nunca pela IA.
2. **Sem valores inventados.** Campo ausente no documento vai como `null`. A IA não completa datas, quantidades ou identificadores por dedução.
3. **Classificação é só sugestão.** A IA pode sugerir o tipo de evento (`tipo_sugerido`), com nível de confiança. A classificação definitiva é feita no sistema (RN-05).
4. **Rastreável até a página.** Cada lançamento indica a página e o texto original de onde saiu.
5. **Totais do documento vêm junto.** Saldos iniciais e finais, totais do período e acumulados no ano (YTD) são extraídos para que o sistema confira se a extração está completa (ver C-01 a C-04 em [06-controles-e-conciliacoes.md](06-controles-e-conciliacoes.md)). É a principal defesa contra erro de extração.
6. **Números como texto decimal.** Valores vão como string com ponto decimal (`"1234.56"`), para não perder precisão. Datas em ISO 8601 (`"2026-10-27"`).

## Estrutura

Um arquivo JSON por documento PDF.

```json
{
  "versao_formato": "1.0",
  "extracao": {
    "extrator": "nome/modelo da IA",
    "data_extracao": "2026-12-10",
    "arquivo_origem": "schwab_5914_2026-10.pdf",
    "hash_sha256_origem": "…",
    "paginas": 14,
    "observacoes": "texto livre da IA sobre trechos ilegíveis ou dúbios"
  },
  "documento": {
    "tipo": "extrato_mensal",
    "instituicao": "Charles Schwab",
    "pais": "US",
    "conta": "XXXX-3640",
    "titulares": ["TITULAR_1"],
    "moeda": "USD",
    "periodo_inicio": "2026-10-01",
    "periodo_fim": "2026-10-31"
  },
  "saldos": {
    "caixa_inicial": "1234.56",
    "caixa_final": "2345.67",
    "valor_total_conta_final": "…"
  },
  "totais_declarados": [
    { "rotulo_original": "Sales/Redemptions", "periodo": "mes", "valor": "62753.78" },
    { "rotulo_original": "Accrued Interest Paid", "periodo": "ano", "valor": "13779.59" }
  ],
  "posicoes": [
    {
      "data": "2026-10-31",
      "descricao_original": "VALE SA NT ISIN#US91912EAA38 5.625% 09/11/42 …",
      "ticker": null,
      "cusip": "91912EAA3",
      "isin": "US91912EAA38",
      "classe_sugerida": "renda_fixa",
      "quantidade": "43000",
      "valor_nominal": "43000",
      "custo_informado": "44720.00",
      "valor_mercado": "…",
      "juros_acumulados": "…",
      "pagina": 5
    }
  ],
  "lancamentos": [
    {
      "id_local": "L001",
      "data_operacao": "2026-10-27",
      "data_liquidacao": "2026-10-28",
      "descricao_original": "Sale CATERPILLAR INC",
      "tipo_original": "Sale",
      "tipo_sugerido": "venda",
      "confianca": "alta",
      "ativo": {
        "descricao": "CATERPILLAR INC",
        "ticker": "CAT",
        "cusip": null,
        "isin": null
      },
      "quantidade": "10",
      "preco_unitario": "500.00",
      "valor_bruto": "5000.00",
      "juros_corridos": null,
      "taxas": "0.00",
      "imposto_retido": "0.00",
      "valor_liquido": "5000.00",
      "moeda": "USD",
      "pagina": 8,
      "trecho_original": "10/27 10/28 Sale CATERPILLAR INC 10 500.00 5,000.00"
    }
  ],
  "informe_fiscal": null
}
```

### Tipos de documento (`documento.tipo`)

`extrato_mensal`, `extrato_trimestral`, `historico_transacoes`, `nota_corretagem`, `informe_1099`, `informe_1042s`, `declaracao_exterior` (ex.: 1040), `comprovante_imposto`, `outro`.

Para informes fiscais, o bloco `informe_fiscal` traz os campos do formulário (ex.: 1099-INT box 1, box 3, box 4; 1099-B; 1042-S box 1, 2, 7a) com o rótulo original de cada um.

### Campos obrigatórios

- `versao_formato`, `extracao.hash_sha256_origem`, `documento.tipo`, `documento.instituicao`, `documento.conta`, `documento.moeda`, `documento.periodo_inicio`, `documento.periodo_fim`.
- Em cada lançamento: `id_local`, pelo menos uma data, `descricao_original`, `valor_bruto` ou `valor_liquido`, `moeda`, `pagina`, `trecho_original`.

## Validação na importação

O sistema rejeita o arquivo inteiro se:
- o JSON não segue o formato;
- falta campo obrigatório;
- um número ou data não pode ser interpretado;
- o mesmo PDF (mesmo hash) já foi importado para o mesmo cliente.

O sistema aceita o arquivo, mas gera pendência, quando:
- os totais declarados não batem com a soma dos lançamentos (C-01);
- o saldo inicial + movimentos ≠ saldo final (C-02);
- o período se sobrepõe a outro documento da mesma conta (possível duplicidade; C-05);
- há lançamentos com `confianca` baixa ou sem `tipo_sugerido`;
- há ativo que não foi possível ligar a um ativo já cadastrado.

## Instruções para a IA extratora (rascunho)

O prompt da IA deve, no mínimo, dizer:

- Transcreva todas as linhas de movimentação, inclusive as do fundo de sweep, transferências, taxas e estornos.
- Não some, não agrupe e não omita linhas.
- Não converta moeda e não calcule ganho ou imposto.
- Preencha `null` para o que não está no documento.
- Copie para `totais_declarados` todo total, subtotal e acumulado no ano que o documento mostrar, com o rótulo original.
- Para cada linha, informe a página e o trecho original.
- Registre em `extracao.observacoes` qualquer trecho ilegível, cortado ou ambíguo.
- Siga este formato exatamente; não acrescente campos.

O prompt completo deve ser versionado junto com o software, e a versão usada fica registrada em `extracao.extrator`.
