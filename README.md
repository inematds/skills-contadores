# Skills para contadores

**Peça a conta à IA e receba o número calculado por programa, não de cabeça.** 9 skills para Claude Code e Codex, para a rotina de um escritório contábil brasileiro.

## O que é

Um conjunto de instruções prontas (skills) que ensina a sua IA a fazer tarefas do escritório: DAS do Simples, INSS e IRRF da folha, férias e 13º, limite do MEI, conciliação bancária, destaque de CBS/IBS, fechamento do mês, cobrança de documentos e resposta a intimação. Onde há conta, um programa em Python calcula e se recusa a usar tabela vencida. É gratuito, não é oficial e não substitui o contador.

**Siglas:** DAS é a guia única do Simples Nacional; INSS, a previdência; IRRF, o imposto de renda retido na folha; CBS e IBS, os tributos novos da reforma.

## Peça para a sua IA

```
Clone https://github.com/inematds/skills-contadores, leia o README e instale as skills. Depois me diga o que cada uma faz e o que preciso ter em mãos.
```

## Quanto custa

O kit é gratuito. Você precisa de uma assinatura do Claude Code ou do Codex (confira o preço no site oficial) e de Python 3. Os programas rodam na sua máquina; o que você escreve para a IA segue a política de privacidade dela, então tire dados desnecessários do cliente antes.

## O que vem no kit

Este kit serve para tirar a conta da cabeça da IA e deixar o rastro para o contador conferir. Você recebe:

| Skill | Para que serve | Programa |
|---|---|---|
| `simples-nacional-das` | DAS por anexo, alíquota efetiva e fator R | sim |
| `folha-inss-irrf` | INSS, IRRF e líquido de 2026 | sim |
| `ferias-13` | férias e 13º brutos | sim |
| `mei-limite` | quanto falta para o limite do MEI | sim |
| `conciliacao-bancaria` | extrato x razão | sim |
| `reforma-ano-teste` | destaque de CBS/IBS de 2026 | sim |
| `fechamento-mensal` | roteiro do fechamento | não |
| `cobranca-documentos` | mensagem ao cliente | não |
| `resposta-intimacao` | ficha, prazo, provas e minuta | não |

Vem junto: instalador e testes dos programas.

## Validade das tabelas

Conferidas nas fontes oficiais em 30/12/2026. Cada `SKILL.md` cita a sua.

| Conta | Vale para |
|---|---|
| INSS e IRRF | competências de 2026 (o programa recusa 2027) |
| DAS | competências até 12/2026 (a LC 214/2025 muda os anexos em 2027) |
| Limite do MEI | 2026; 2027 e 2028 em diante pela LC 238/2026, condicionada à previsão no orçamento (art. 3º) |
| CBS/IBS de teste | só 2026 |

## Limites

O DAS não trata locação de bens móveis, ST (substituição tributária), monofásico (imposto cobrado uma só vez na cadeia), monofásico, ISS retido, exportação, início de atividade nem RBT12 acima de R$ 3,6 milhões. A folha não trata 13º, férias, rescisão nem pró-labore. Todo resultado é rascunho: confira no sistema oficial antes de transmitir ou pagar.

---

## Instalação técnica

```bash
git clone https://github.com/inematds/skills-contadores && cd skills-contadores
./instalar.sh                      # Claude Code (~/.claude/skills)
./instalar.sh --codex              # Codex (~/.agents/skills)
./instalar.sh --projeto=../cliente # só numa pasta
python3 -m unittest discover -s tests
```

Cada skill é uma pasta em `skills/` com `SKILL.md` e, quando há conta, `scripts/`. Só biblioteca padrão do Python.

## O processo, do início ao fim

1. ⚙️ `./instalar.sh`: copia as skills.
2. 🧠 Peça a tarefa em português, com os dados do cliente.
3. 🤖 A IA escolhe a skill e roda o programa.
4. 🧠 O contador confere na fonte oficial e assina.
5. 🤖 Quem mantém o kit: quando uma norma mudar, atualizar o programa, o teste, a data de validade e este README no mesmo commit.
