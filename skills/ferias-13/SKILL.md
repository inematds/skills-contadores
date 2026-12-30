---
name: ferias-13
description: >-
  Calcula os valores brutos de férias (com 1/3 e abono) e do 13º proporcional por script. Use para férias, 13º, décimo terceiro, abono pecuniário ou dias de direito por faltas.
---

# ferias-13

## Peça
Salário (somando a média das variáveis), meses do ano com 15 dias ou mais de serviço (13º), faltas injustificadas no período aquisitivo e se vai vender 1/3 das férias.

## Rode
`python3 <pasta-desta-skill>/scripts/ferias13.py ferias --salario 3000 --faltas 0 --abono`
`python3 <pasta-desta-skill>/scripts/ferias13.py 13 --salario 3000 --meses 7`

O adiantamento do 13º (1ª parcela) é metade do salário do mês anterior (Lei 4.749/1965, art. 2º), ajustada a quem foi admitido no ano; o programa não o calcula.

Escreva os valores sem ponto de milhar e com ponto nos centavos: 6.000,50 vira `6000.50`.

## Entregue
Cada parcela em linha, o total bruto e o aviso de que INSS, IRRF e FGTS ainda faltam. Confira a convenção coletiva.

Fontes: Constituição, art. 7º, XVII; CLT, arts. 130 e 143; Lei 4.090/1962.

## Sempre
- Se o programa responder `ERRO`, mostre a mensagem, diga o que falta e pare. Não faça a conta por fora, nem com tabela que você encontrou, nem como estimativa.
- Responda em português, curto. Entregue rascunho para o contador revisar; a responsabilidade técnica é dele.
- Antes de usar número de cliente, confirme a competência. Não invente dado que faltar: pergunte.
- Não envie dados do cliente a serviço externo e não transmita declaração nem pague guia.
