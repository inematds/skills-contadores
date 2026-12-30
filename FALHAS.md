# Falhas

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-30 | o programa recusou 2027 e a IA (Claude Code e Codex) calculou o DAS por fora, com tabela que ela achou | regra nas 6 skills com programa: no `ERRO`, mostrar a mensagem e parar; testado de novo nas duas | prompt |
| 2026-12-30 | conciliação: DP quadrática e par errado em data exata | pareamento em ordem de data, datas exatas primeiro quando não custa par | prompt |
| 2026-12-30 | conciliação: RecursionError com 1.000 valores iguais | pareamento sem recursão | prompt |
| 2026-12-30 | INSS truncado no total, IRRF sem mês de pagamento e sem dispensa de R$ 10, MEI proporcional de 2027, entradas inválidas aceitas | regras conferidas na fonte e validação de entrada, com teste | prompt |
