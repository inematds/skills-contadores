---
name: reforma-ano-teste
description: >-
  Explica e calcula o destaque de CBS 0,9% e IBS 0,1% nos documentos de 2026 e diz o que muda em 2027. Use para reforma tributária, CBS, IBS, ano de teste ou destaque na nota.
---

# reforma-ano-teste

## Peça
Data do fato gerador, base de cálculo, se a empresa é do Simples e se há redução de alíquota.

Antes de calcular, identifique o regime: combustível e biocombustível do regime específico (arts. 172 a 180) ficam de fora; alíquota reduzida usa `--reducao`. CBS é o tributo federal novo e IBS o dos estados e municípios; fato gerador é a operação que faz o tributo nascer; obrigações acessórias são os documentos e declarações exigidos.

## Rode
`python3 <pasta-desta-skill>/scripts/destaque.py --data 2026-12-15 --base 1000`

Escreva os valores sem ponto de milhar e com ponto nos centavos: 6.000,50 vira `6000.50`.

## O que dizer ao cliente
- 2026: valores de teste. Quem cumpre as obrigações acessórias fica dispensado de recolher (art. 348, § 1º); o que for recolhido compensa com PIS e Cofins (art. 348, I).
- Simples Nacional: as alíquotas de teste não se aplicam (art. 348, III, c).
- 2027: a CBS passa a ser cobrada e o IBS fica em 0,05% estadual mais 0,05% municipal em 2027 e 2028 (arts. 344 e 347), com as reduções e regimes específicos do art. 344. Não informe a alíquota da CBS de 2027 sem a norma que a fixar.

Fonte: LC 214/2025, https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm

## Sempre
- Se o programa responder `ERRO`, mostre a mensagem, diga o que falta e pare. Não faça a conta por fora, nem com tabela que você encontrou, nem como estimativa.
- Responda em português, curto. Entregue rascunho para o contador revisar; a responsabilidade técnica é dele.
- Antes de usar número de cliente, confirme a competência. Não invente dado que faltar: pergunte.
- Não envie dados do cliente a serviço externo e não transmita declaração nem pague guia.
