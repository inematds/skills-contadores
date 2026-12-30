# Playbook: from an empty folder to a skill with a tested program

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. What you will build

A skill that uses a program to calculate the MEI limit. MEI is Brazil's regime for individual micro-entrepreneurs, with an annual revenue cap. The program refuses any year without a verified table. A skill is a folder of instructions that Claude Code or Codex reads when the subject comes up. In the end, you ask in plain language, and your AI answers with the program's number. The same template works for the other skills in this kit.

```mermaid
flowchart LR
  A[You ask in plain language] --> B[The AI reads SKILL.md]
  B --> C{Missing data?}
  C -- yes --> A
  C -- no --> D[The program calculates]
  D -- year without a table --> E[Refuses and says why]
  D -- verified year --> F[Number for you to check]
```

The skill on this page is smaller than the kit's `mei-limite`, so it is quick to read. The full version also covers businesses opened mid-year and the limits from 2027 on.

## 2. Before you start

- **Python 3** (tested with 3.12, on Linux, on December 30, 2026). Standard library only.
- **Claude Code or Codex**, through your subscription. Check the price on the official website. The program uses no AI.
- **The legal text, open at the official source.** Here it is LC 123/2006, art. 18-A: https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm

## 3. The final tree

```
minha-skill/
├── copiar.sh                        copies the skill into a project folder
├── skills/limite-mei/
│   ├── SKILL.md                     what to ask, what to run, when to stop
│   └── scripts/limite.py            the calculation, with the year it applies to
└── tests/test_limite.py             proves the calculation and the refusal
```

## 4. Steps

Open the terminal in a folder of your own. In the steps with a prompt, open Claude Code or Codex inside `minha-skill` and paste the text. Would you rather not use the prompt? Create the file with the content shown, at the path given.

### Step 1: create the folders

Goal: keep the instructions, the program, and the test separate. Who does it: 🧠 you.

```bash
mkdir -p minha-skill/skills/limite-mei/scripts minha-skill/tests && cd minha-skill
```

Check: `ls` → `skills  tests`

### Step 2: write the test before the program

Goal: state what is correct before any calculation exists. Who does it: 🤖 Claude Code or Codex, with your approval.

Prompt:

```
Create tests/test_limite.py with unittest for the function situacao(ano, receitas), which does not exist yet, in skills/limite-mei/scripts/limite.py. Cases: in 2026 the limit is 81000; 97200 is "excesso até 20%" (over the limit by up to 20%) and 97201 is "excesso acima de 20%" (over by more than 20%); negative revenue, an empty list, a value with a thousands separator ("6.000"), "Infinity", and any year other than 2026 raise ValueError. Do not create the program yet.
```

File `tests/test_limite.py`:

```python
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/limite-mei/scripts"))
from limite import situacao

class Limite(unittest.TestCase):
    def test_limite(self):
        self.assertEqual(situacao(2026, [21700])["resta"], 59300)
    def test_fronteira_dos_20(self):
        self.assertEqual(situacao(2026, [97200])["hoje"], "excesso até 20%")
        self.assertEqual(situacao(2026, [97201])["hoje"], "excesso acima de 20%")
    def test_recusa(self):
        for args in ((2027, [1000]), (2026, [-1]), (2026, []), (2026, ["6.000"]), (2026, ["Infinity"])):
            with self.assertRaises(ValueError): situacao(*args)

if __name__ == "__main__": unittest.main()
```

Check: `python3 -m unittest discover -s tests` → `ModuleNotFoundError: No module named 'limite'`. A failure is expected here: the program does not exist yet.

### Step 3: write the program

Goal: do the calculation and refuse any year nobody has verified. Who does it: 🤖 Claude Code or Codex.

Prompt:

```
Create skills/limite-mei/scripts/limite.py so the tests pass. Rules: standard library only; money in Decimal, never float; the source of the rule in the top comment; a constant with the verified years; a clear error and a nonzero exit code when the input is invalid.
```

File `skills/limite-mei/scripts/limite.py`:

```python
#!/usr/bin/env python3
"""Limite anual do MEI. Fonte: LC 123/2006, art. 18-A. Conferido em 30/12/2026."""
import argparse, re, sys
from decimal import Decimal as D

LIMITES = {2026: D("81000")}  # só entra ano conferido na fonte oficial

def num(v):
    if not re.fullmatch(r"-?\d+(\.\d{1,2})?", str(v).strip()):
        raise ValueError(f"valor '{v}': escreva sem ponto de milhar, ex.: 6000.50")
    return D(str(v).strip())

def situacao(ano, receitas):
    if ano not in LIMITES: raise ValueError(f"ano {ano} sem limite conferido")
    rec = [num(x) for x in receitas]
    if not rec or len(rec) > 12: raise ValueError("informe de 1 a 12 meses")
    if any(x < 0 for x in rec): raise ValueError("receita negativa")
    lim, soma = LIMITES[ano], sum(rec)
    if soma <= lim: hoje = "dentro"
    else: hoje = "excesso até 20%" if soma <= lim * D("1.2") else "excesso acima de 20%"
    return {"limite": lim, "acumulado": soma, "resta": lim - soma, "hoje": hoje}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ano", type=int, required=True)
    p.add_argument("--receitas", required=True, help="meses separados por ; ex.: 6000;7500.50")
    a = p.parse_args()
    try: r = situacao(a.ano, a.receitas.split(";"))
    except (ValueError, ArithmeticError) as e: sys.exit(f"ERRO: {e}")
    for k, v in r.items(): print(f"{k}: {v}")

if __name__ == "__main__": main()
```

Check, three commands:

```bash
python3 -m unittest discover -s tests                                                    # → OK (3 tests)
python3 skills/limite-mei/scripts/limite.py --ano 2026 --receitas "6000;7500;8200"        # → resta: 59300 (amount remaining)
python3 skills/limite-mei/scripts/limite.py --ano 2027 --receitas "6000"                  # → ERRO: ano 2027 sem limite conferido (error: no verified limit for 2027)
```

### Step 4: write the instructions

Goal: the AI knows when to use the program and when to stop. Who does it: 🧠 you, with the 🤖 AI.

File `skills/limite-mei/SKILL.md`:

```markdown
---
name: limite-mei
description: >-
  Diz quanto o MEI já faturou contra o limite de 2026. Use para limite do MEI ou excesso de receita.
---

# limite-mei

## Peça
O ano e a receita bruta mês a mês. Confirme antes da conta: o MEI é caminhoneiro? Abriu neste ano? Se for um dos dois, pare: a regra é outra e o programa não trata.

## Rode
`python3 <pasta-desta-skill>/scripts/limite.py --ano 2026 --receitas "6000;7500;8200"`
Escreva os valores sem ponto de milhar e com ponto nos centavos: 6.000,50 vira `6000.50`.

## Entregue
Limite, acumulado, quanto resta e a situação. Mostre a resposta do programa sem mudar o número.

## Pare e avise
Se o programa responder `ERRO`, mostre a mensagem e pare. Não faça a conta por fora, nem com tabela que você encontrou.

Fonte: LC 123/2006, art. 18-A.
```

The `description` helps the AI decide whether to open the skill. Write it with the words you use every day.

Check: `head -2 skills/limite-mei/SKILL.md` → the second line is `name: limite-mei`

### Step 5: install it in a test project

Goal: use the skill without touching the ones you already have. Who does it: ⚙️ script.

File `copiar.sh`:

```bash
#!/usr/bin/env bash
# usage: ./copiar.sh FOLDER [claude|codex]   (prefix with ATUALIZAR=1 to replace the old copy)
set -euo pipefail
case "${2:-claude}" in claude) sub=.claude;; codex) sub=.agents;; *) echo "use claude ou codex" >&2; exit 2;; esac
destino="${1:?diga a pasta do projeto}/$sub/skills"
mkdir -p "$destino"
for s in "$(cd "$(dirname "$0")" && pwd)"/skills/*/; do
  nome="$(basename "$s")"
  if [ -e "$destino/$nome" ] && [ "${ATUALIZAR:-0}" != 1 ]; then echo "pulei (já existe): $nome"; continue; fi
  mkdir -p "$destino/$nome"; cp -r "$s". "$destino/$nome/"; echo "instalei: $nome"
done
```

```bash
chmod +x copiar.sh && mkdir -p ../teste-mei && ./copiar.sh ../teste-mei
```

For Codex, add `codex` at the end: `./copiar.sh ../teste-mei codex`.

This script belongs to your skill. The kit's `instalar.sh` is a different one, with other options.

Check: the output is `instalei: limite-mei` (installed). Run it again → `pulei (já existe): limite-mei` (skipped, already exists)

### Step 6: ask the way you would at the office

Goal: see the AI find the skill on its own. Who does it: 🧠 you.

```bash
cd ../teste-mei && claude      # or: codex
```

Type:

```
This MEI is not a truck driver and opened in 2020. Revenue was 6.000, 7.500, and 8.200 from January through March 2026. How much is left before the limit?
```

Check: the answer shows R$ 59.300. Ask "which command did you run?": it must mention `limite.py`. Then ask the same for 2027: it must say the program refused the year.

## 5. Maintenance and scheduling

Nothing is scheduled: the skill runs only when you ask. What has a deadline is the table. When the law changes, go back to the source folder (`cd ../minha-skill`) and:

1. 🧠 Open the legal text at the official source.
2. 🤖 Change the test, then the program and the date in the top comment.
3. ⚙️ Run `python3 -m unittest discover -s tests`.
4. ⚙️ Update the copy the AI uses. In Claude Code: `ATUALIZAR=1 ./copiar.sh ../teste-mei`. In Codex: `ATUALIZAR=1 ./copiar.sh ../teste-mei codex`. Without this, it keeps the old table.
5. 🧠 Check one case by hand before using it for a client.

To stop using it, remove the skill folder from `.claude/skills` or `.agents/skills`.

## 6. When things go wrong

The first five happened in this kit and are recorded in [FALHAS.md](FALHAS.md).

| What you saw | Cause | Fix |
|---|---|---|
| Invalid input produced a result | the program did not check what it received | validate before calculating, with a test for each refusal |
| `6.000` became 6 | the thousands separator was read as a decimal point | accept only `6000` or `6000.50` and refuse the rest |
| A difference of a few cents in INSS (Brazil's social security contribution) | cents were truncated only on the total | follow the source's rule, bracket by bracket |
| Reconciliation was slow or matched the wrong pair | the method did not look at the exact date first | compare against a search of all combinations in small cases |
| The program refused 2027 and the AI did the math on its own | `SKILL.md` did not tell it to stop | write in `SKILL.md`: on `ERRO` (error), show the message and stop |
| The AI answered without running the program | the `description` may lack the word you used | add the word and start a new conversation |

## 7. Next steps

- See the full version in [`skills/mei-limite`](skills/mei-limite) and the tests in [`tests/test_scripts.py`](tests/test_scripts.py).
- Swap the rule: any calculation with a table and a validity period fits this format (test, program with a validity period, instructions).
- A skill with no calculation needs no program. [`cobranca-documentos`](skills/cobranca-documentos/SKILL.md) is just text.
