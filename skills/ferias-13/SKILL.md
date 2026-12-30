---
name: ferias-13
description: >-
  Calcula os valores brutos de férias (com 1/3 e abono) e do 13º proporcional por script. Use para férias, 13º, décimo terceiro, abono pecuniário ou dias de direito por faltas.
---

# ferias-13

## Peça
Salário (somando a média das variáveis), meses trabalhados no ano (13º), faltas injustificadas no período aquisitivo e se vai vender 1/3 das férias.

## Rode
`python3 <pasta-desta-skill>/scripts/ferias13.py ferias --salario 3000 --faltas 0 --abono`
`python3 <pasta-desta-skill>/scripts/ferias13.py 13 --salario 3000 --meses 7`

## Entregue
Cada parcela em linha, o total bruto e o aviso de que INSS, IRRF e FGTS ainda faltam. Confira a convenção coletiva.

Fontes: Constituição, art. 7º, XVII; CLT, arts. 130 e 143; Lei 4.090/1962.

## Sempre
- Responda em português, curto. Entregue rascunho para o contador revisar; a responsabilidade técnica é dele.
- Antes de usar número de cliente, confirme a competência. Não invente dado que faltar: pergunte.
- Não envie dados do cliente a serviço externo e não transmita declaração nem pague guia.
