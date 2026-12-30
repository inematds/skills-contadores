# Skills for Brazilian accountants

[![Skills for Brazilian accountants: stop redoing the math AI did in its head](guia/assets/banner-en.jpg)](https://inematds.github.io/skills-contadores/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

**Ask your AI for a calculation and get a number computed by a program, not in its head.** 9 skills for Claude Code and Codex, built for the routine of a Brazilian accounting firm.

## 📖 User guide

Step by step, in plain language: **https://inematds.github.io/skills-contadores/guia/en/**

Want to create your own skill with a program and a test? Follow the **[playbook, from empty folder to result](PLAYBOOK.en.md)**.

## What it is

A set of ready-made instructions (skills) that teaches your AI to do accounting office tasks:

- DAS (the single payment slip of the Simples Nacional tax regime)
- Payroll INSS (social security) and IRRF (income tax withheld at source)
- Vacation pay and 13th salary
- The revenue limit for MEI (individual micro-entrepreneur)
- Bank reconciliation
- Showing CBS and IBS (the new reform taxes) on invoices
- Month-end closing
- Document requests to clients
- Replies to tax authority notices

Wherever there is math, a Python program does the calculation and refuses to use an outdated table. The kit is free, unofficial, and does not replace your accountant.

## Ask your AI

```
Read the README at https://github.com/inematds/skills-contadores and tell me what each skill does, what it doesn't cover, and what I need to have on hand. Only after I say yes, download the kit, run the tests, and install the skills, without deleting any I already have.
```

## How much it costs

The kit is free. You need a Claude Code or Codex subscription (check the price on the official website) and Python 3. The programs run on your machine. What you type to the AI is subject to its privacy policy, so remove any unnecessary client data first.

## What's in the kit

This kit takes the math out of the AI's head and leaves a trail for the accountant to check. You get:

| Skill | What it's for | Program |
|---|---|---|
| `simples-nacional-das` | DAS by annex (rate schedule), effective rate, and Factor R (payroll-to-revenue ratio) | yes |
| `folha-inss-irrf` | INSS, IRRF, and net pay for 2026 | yes |
| `ferias-13` | gross vacation pay and 13th salary | yes |
| `mei-limite` | how much room is left under the MEI limit | yes |
| `conciliacao-bancaria` | bank statement vs. ledger | yes |
| `reforma-ano-teste` | CBS/IBS amounts shown in 2026 | yes |
| `fechamento-mensal` | month-end closing checklist | no |
| `cobranca-documentos` | message to the client | no |
| `resposta-intimacao` | case summary, deadline, evidence, and draft reply | no |

Also included: an installer, 25 tests for the programs, and the [playbook](PLAYBOOK.en.md) for creating your own skill.

## Table validity

Checked against official sources on December 30, 2026. Each `SKILL.md` cites its own.

| Calculation | Valid for |
|---|---|
| INSS | 2026 payroll periods |
| IRRF | payments made in 2026 |
| DAS | periods through 12/2026 (LC 214/2025 changes the annexes in 2027) |
| MEI limit | 2026; 2027, and 2028 onward, under LC 238/2026, subject to provision in the government budget (art. 3) |
| CBS/IBS test rates | 2026 only |

## Limitations

The DAS calculation does not cover:

- Rental of movable property
- ST (tax substitution)
- Single-phase taxation (tax collected only once in the supply chain)
- ISS (municipal service tax) withheld at source
- Exports
- Newly started businesses
- RBT12 (gross revenue for the last 12 months) above R$ 3.6 million

The payroll calculation does not cover 13th salary, vacation pay, termination pay, or pró-labore (partners' compensation).

When the program refuses, the skill tells the AI to stop. An AI can disobey, though: a number that did not come from the program is not to be used. Every result is a draft. Check it in the official system before filing or paying.

---

## Technical installation

```bash
git clone https://github.com/inematds/skills-contadores && cd skills-contadores
./instalar.sh                      # Claude Code (~/.claude/skills)
./instalar.sh --codex              # Codex (~/.agents/skills)
./instalar.sh --projeto=../cliente # a single folder only
python3 -m unittest discover -s tests
```

Each skill is a folder in `skills/` with a `SKILL.md` and, where there is math, `scripts/`. Python standard library only.

## The process, from start to finish

1. ⚙️ `./instalar.sh`: copies the skills.
2. 🧠 Request the task in Portuguese, with the client's data.
3. 🤖 The AI picks the skill and runs the program.
4. 🧠 The accountant checks the result against the official source and signs off.
5. 🤖 For whoever maintains the kit: when a regulation changes, update the program, the test, the validity date, and this README in the same commit.
