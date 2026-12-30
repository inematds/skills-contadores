---
name: folha-inss-irrf
description: >-
  Calcula INSS e IRRF mensais do empregado em 2026, com a redução da Lei 15.270/2025, e o líquido. Use para holerite, desconto de INSS, IRRF na folha ou conferência de folha.
---

# folha-inss-irrf

## Peça
Competência (mês trabalhado, rege o INSS), mês do pagamento (rege o IRRF), salário bruto tributável do mês, número de dependentes e pensão alimentícia, se houver.

## Rode
`python3 <pasta-desta-skill>/scripts/folha.py --competencia 2026-11 --pagamento 2026-12 --bruto 6000 --dependentes 1`

Escreva os valores sem ponto de milhar e com ponto nos centavos: 6.000,50 vira `6000.50`.

## Entregue
INSS, dedução usada (legal ou simplificada), base, IRRF antes e depois da redução e líquido. Compare com o sistema de folha e aponte a diferença, se existir.

O INSS é truncado faixa a faixa; sistema que usa a parcela a deduzir pode diferir em centavos (no teto, R$ 988,07 x R$ 988,09). IRRF de até R$ 10,00 não é retido.

## Pare e avise
13º, férias, rescisão, pró-labore, autônomo e mais de um vínculo seguem regra própria e não estão no script. Competência fora de 2026: as tabelas venceram.

Fontes: Portaria Interministerial MPS/MF 13/2026 (https://www.gov.br/inss/pt-br/direitos-e-deveres/inscricao-e-contribuicao/tabela-de-contribuicao-mensal) e tabelas da Receita Federal 2026 (https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda/tabelas/2026).

## Sempre
- Se o programa responder `ERRO`, mostre a mensagem, diga o que falta e pare. Não faça a conta por fora, nem com tabela que você encontrou, nem como estimativa.
- Responda em português, curto. Entregue rascunho para o contador revisar; a responsabilidade técnica é dele.
- Antes de usar número de cliente, confirme a competência. Não invente dado que faltar: pergunte.
- Não envie dados do cliente a serviço externo e não transmita declaração nem pague guia.
