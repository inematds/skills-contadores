# Playbook: da pasta vazia a uma skill com programa testado

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. O que você vai construir

Uma skill que calcula o limite do MEI por programa e recusa ano sem tabela conferida. Skill é uma pasta com instruções que o Claude Code ou o Codex lê quando o assunto aparece. No fim, você pede em português e a sua IA responde com o número do programa. O mesmo molde serve para as outras skills deste kit.

```mermaid
flowchart LR
  A[Você pede em português] --> B[A IA lê o SKILL.md]
  B --> C{Faltou dado?}
  C -- sim --> A
  C -- não --> D[O programa calcula]
  D -- ano sem tabela --> E[Recusa e diz por quê]
  D -- ano conferido --> F[Número para você conferir]
```

A skill desta página é menor que a `mei-limite` do kit, para caber na leitura. A completa trata também a abertura no meio do ano e os limites de 2027 em diante.

## 2. Antes de começar

- **Python 3** (testado com 3.12, em Linux, em 30/12/2026). Só biblioteca padrão.
- **Claude Code ou Codex**, pela sua assinatura. Confira o preço no site oficial. O programa não gasta IA.
- **A norma aberta na fonte oficial.** Aqui é a LC 123/2006, art. 18-A: https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm

## 3. A árvore final

```
minha-skill/
├── copiar.sh                        copia a skill para a pasta de um projeto
├── skills/limite-mei/
│   ├── SKILL.md                     o que perguntar, o que rodar, quando parar
│   └── scripts/limite.py            a conta, com o ano em que ela vale
└── tests/test_limite.py             prova a conta e a recusa
```

## 4. Passos

Abra o terminal numa pasta sua. Nos passos com prompt, abra o Claude Code ou o Codex dentro de `minha-skill` e cole o texto. Prefere não usar o prompt? Crie o arquivo com o conteúdo mostrado, no caminho indicado.

### Passo 1: criar as pastas

Objetivo: separar a instrução, o programa e o teste. Quem faz: 🧠 você.

```bash
mkdir -p minha-skill/skills/limite-mei/scripts minha-skill/tests && cd minha-skill
```

Conferência: `ls` → `skills  tests`

### Passo 2: escrever o teste antes do programa

Objetivo: dizer o que é certo antes de existir conta. Quem faz: 🤖 Claude Code ou Codex, com o seu sim.

Prompt:

```
Crie tests/test_limite.py com unittest para a função situacao(ano, receitas), que ainda não existe, em skills/limite-mei/scripts/limite.py. Casos: em 2026 o limite é 81000; 97200 é "excesso até 20%" e 97201 é "excesso acima de 20%"; receita negativa, lista vazia, valor com ponto de milhar ("6.000"), "Infinity" e ano diferente de 2026 dão ValueError. Não crie o programa ainda.
```

Arquivo `tests/test_limite.py`:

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

Conferência: `python3 -m unittest discover -s tests` → `ModuleNotFoundError: No module named 'limite'`. Falhar aqui é o esperado: o programa ainda não existe.

### Passo 3: escrever o programa

Objetivo: fazer a conta e recusar o ano que ninguém conferiu. Quem faz: 🤖 Claude Code ou Codex.

Prompt:

```
Crie skills/limite-mei/scripts/limite.py para os testes passarem. Regras: só biblioteca padrão; dinheiro com Decimal, nunca float; a fonte da regra no comentário do topo; uma constante com os anos conferidos; erro claro e saída diferente de zero quando a entrada for inválida.
```

Arquivo `skills/limite-mei/scripts/limite.py`:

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

Conferência, três comandos:

```bash
python3 -m unittest discover -s tests                                                    # → OK (3 testes)
python3 skills/limite-mei/scripts/limite.py --ano 2026 --receitas "6000;7500;8200"        # → resta: 59300
python3 skills/limite-mei/scripts/limite.py --ano 2027 --receitas "6000"                  # → ERRO: ano 2027 sem limite conferido
```

### Passo 4: escrever a instrução

Objetivo: a IA saber quando usar o programa e quando parar. Quem faz: 🧠 você, com a 🤖 IA.

Arquivo `skills/limite-mei/SKILL.md`:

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

A `description` ajuda a IA a decidir se abre a skill. Escreva nela as palavras que você usa no dia a dia.

Conferência: `head -2 skills/limite-mei/SKILL.md` → a segunda linha é `name: limite-mei`

### Passo 5: instalar num projeto de teste

Objetivo: usar a skill sem mexer nas que você já tem. Quem faz: ⚙️ script.

Arquivo `copiar.sh`:

```bash
#!/usr/bin/env bash
# uso: ./copiar.sh PASTA [claude|codex]   (ATUALIZAR=1 na frente troca a cópia antiga)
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

Para o Codex, acrescente `codex` no fim: `./copiar.sh ../teste-mei codex`.

Este script é o da sua skill. O `instalar.sh` do kit é outro e tem outras opções.

Conferência: a saída é `instalei: limite-mei`. Rode de novo → `pulei (já existe): limite-mei`

### Passo 6: pedir como você pediria no escritório

Objetivo: ver a IA achar a skill sozinha. Quem faz: 🧠 você.

```bash
cd ../teste-mei && claude      # ou: codex
```

Escreva:

```
Este MEI não é caminhoneiro e abriu em 2020. Faturou 6.000, 7.500 e 8.200 de janeiro a março de 2026. Quanto falta para o limite?
```

Conferência: a resposta traz R$ 59.300. Pergunte “qual comando você rodou?”: ela tem de citar o `limite.py`. Depois peça o mesmo para 2027: ela tem de dizer que o programa recusou o ano.

## 5. Manutenção e agendamento

Não há nada agendado: a skill só roda quando você pede. O que tem prazo é a tabela. Quando a norma mudar, volte para a pasta de origem (`cd ../minha-skill`) e:

1. 🧠 Abra a norma na fonte oficial.
2. 🤖 Mude o teste, depois o programa e a data no comentário do topo.
3. ⚙️ Rode `python3 -m unittest discover -s tests`.
4. ⚙️ Atualize a cópia que a IA usa. No Claude Code: `ATUALIZAR=1 ./copiar.sh ../teste-mei`. No Codex: `ATUALIZAR=1 ./copiar.sh ../teste-mei codex`. Sem isso, ela continua com a tabela antiga.
5. 🧠 Confira um caso à mão antes de usar com cliente.

Para parar de usar, tire a pasta da skill de dentro de `.claude/skills` ou `.agents/skills`.

## 6. Quando der errado

Os cinco primeiros aconteceram neste kit e estão no [FALHAS.md](FALHAS.md).

| O que apareceu | Causa | Correção |
|---|---|---|
| Entrada inválida virava resultado | o programa não conferia o que recebia | validar antes de calcular, com um teste para cada recusa |
| `6.000` virava 6 | o ponto de milhar era lido como centavos | aceitar só `6000` ou `6000.50` e recusar o resto |
| Diferença de centavos no INSS | corte dos centavos só no total | seguir a regra da fonte, faixa a faixa |
| Conciliação lenta ou com par errado | o método não olhava a data exata primeiro | comparar com a busca de todas as combinações em casos pequenos |
| O programa recusou 2027 e a IA calculou por fora | o `SKILL.md` não mandava parar | escrever no `SKILL.md`: no `ERRO`, mostrar a mensagem e parar |
| A IA respondeu sem rodar o programa | a `description` pode não ter a palavra que você usou | acrescente a palavra e abra uma conversa nova |

## 7. Próximos passos

- Veja a versão completa em [`skills/mei-limite`](skills/mei-limite) e os testes em [`tests/test_scripts.py`](tests/test_scripts.py).
- Troque a regra: conta com tabela e prazo cabe neste formato (teste, programa com validade, instrução).
- Skill sem conta não precisa de programa. A [`cobranca-documentos`](skills/cobranca-documentos/SKILL.md) é só texto.
