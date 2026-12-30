---
name: conciliacao-bancaria
description: >-
  Concilia o extrato do banco com o razão a partir de dois CSVs e lista o que sobrou de cada lado. Use para conciliação bancária, extrato que não bate ou diferença no banco.
---

# conciliacao-bancaria

## Peça
Dois CSVs separados por `;` com o cabeçalho `data;valor;historico` (data DD/MM/AAAA, centavos com vírgula). Se vier PDF ou OFX, converta para esse formato numa cópia e confira a soma antes.

Exemplo:
```
data;valor;historico
03/12/2026;-1250,00;Pagamento fornecedor
```
CSV é a planilha salva como texto; OFX é o arquivo de extrato que o banco exporta. Cartão de crédito (várias vendas num depósito, com taxa) não fecha um para um: confira à parte.

## Rode
`python3 <pasta-desta-skill>/scripts/concilia.py extrato.csv razao.csv --dias 2`

## Entregue
Quantos pares, as duas listas de sobras com soma e, para cada sobra relevante, a causa provável marcada como hipótese (tarifa sem lançamento, cheque em trânsito, lançamento duplicado, data trocada). Nunca lance nada sozinho.

## Sempre
- Se o programa responder `ERRO`, mostre a mensagem, diga o que falta e pare. Não faça a conta por fora, nem com tabela que você encontrou, nem como estimativa.
- Responda em português, curto. Entregue rascunho para o contador revisar; a responsabilidade técnica é dele.
- Antes de usar número de cliente, confirme a competência. Não invente dado que faltar: pergunte.
- Não envie dados do cliente a serviço externo e não transmita declaração nem pague guia.
