---
name: mei-limite
description: >-
  Acompanha quanto o MEI já faturou contra o limite do ano (R$ 81 mil em 2026, R$ 110 mil em 2027, R$ 140 mil a partir de 2028) e projeta o estouro. Use para limite do MEI, excesso ou desenquadramento.
---

# mei-limite

## Peça
Ano, receita bruta mês a mês e, só se o MEI abriu nesse ano, `--abertura <mês>`.

## Rode
`python3 <pasta-desta-skill>/scripts/mei.py --ano 2026 --receitas "6000;7500;8200"`

Escreva os valores sem ponto de milhar e com ponto nos centavos: 6.000,50 vira `6000.50`.

## Entregue
Limite, acumulado, quanto resta, projeção do ano e o efeito: excesso até 20% sai no ano seguinte; acima de 20% é retroativo. Diga que a projeção é média simples e erra em negócio sazonal.

## Pare e avise
Para 2027 em diante (os limites novos dependem de previsão orçamentária, art. 3º), confira o texto vigente da LC 238/2026 e a regulamentação do CGSN. MEI caminhoneiro tem limite próprio e não está no script.

Fontes: LC 123/2006, art. 18-A; LC 238/2026, https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp238.htm

## Sempre
- Se o programa responder `ERRO`, mostre a mensagem, diga o que falta e pare. Não faça a conta por fora, nem com tabela que você encontrou, nem como estimativa.
- Responda em português, curto. Entregue rascunho para o contador revisar; a responsabilidade técnica é dele.
- Antes de usar número de cliente, confirme a competência. Não invente dado que faltar: pergunte.
- Não envie dados do cliente a serviço externo e não transmita declaração nem pague guia.
