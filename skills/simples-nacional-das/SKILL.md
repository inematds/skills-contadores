---
name: simples-nacional-das
description: >-
  Calcula o DAS do Simples Nacional por anexo, com alíquota efetiva e fator R, por script (competências até 12/2026). Use para DAS, PGDAS-D, RBT12, anexo I a V ou fator R.
---

# simples-nacional-das

## Peça
Competência, RBT12, receita do mês separada por anexo e, se a atividade for sujeita ao fator R, a folha de 12 meses (salários, pró-labore, CPP recolhida e FGTS; LC 123, art. 18, § 24).

Termos: DAS é a guia única do Simples; PGDAS-D é o programa oficial que a gera; RBT12 é a receita bruta dos 12 meses anteriores; CPP é a contribuição previdenciária patronal. Cliente no regime de caixa: a receita do mês é a recebida (o RBT12 segue por competência).

## Rode (um comando por anexo)
`python3 <pasta-desta-skill>/scripts/das.py --competencia 2026-11 --rbt12 720000 --receita 60000 --anexo I`
Atividade do fator R: troque `--anexo` por `--folha12 210000`.

Escreva os valores sem ponto de milhar e com ponto nos centavos: 6.000,50 vira `6000.50`.

## Entregue
Tabela por anexo (receita, faixa, alíquota efetiva, DAS), o total e o que conferir no PGDAS-D.

## Pare e avise
Locação de bens móveis (usa o Anexo III sem a parte do ISS), RBT12 ou receita do ano acima de R$ 3,6 milhões, menos de 12 meses de atividade, ST, monofásico, ISS retido ou exportação: o script não trata. Competência de 2027 em diante: a LC 214/2025 muda os anexos; atualize as tabelas antes.

Fonte: LC 123/2006, Anexos I a V, https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm

## Sempre
- Se o programa responder `ERRO`, mostre a mensagem, diga o que falta e pare. Não faça a conta por fora, nem com tabela que você encontrou, nem como estimativa.
- Responda em português, curto. Entregue rascunho para o contador revisar; a responsabilidade técnica é dele.
- Antes de usar número de cliente, confirme a competência. Não invente dado que faltar: pergunte.
- Não envie dados do cliente a serviço externo e não transmita declaração nem pague guia.
