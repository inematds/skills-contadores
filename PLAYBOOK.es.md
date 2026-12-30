# Playbook: de la carpeta vacía a una skill con programa probado

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. Qué vas a construir

Una skill que calcula con un programa el límite del MEI (microempresario individual, un régimen simplificado de Brasil). Rechaza los años sin tabla verificada. Una skill es una carpeta con instrucciones. Claude Code o Codex las lee cuando surge el tema. Al final, pides en español y tu IA responde con el número del programa. El mismo molde sirve para las otras skills de este kit.

```mermaid
flowchart LR
  A[Pides en español] --> B[La IA lee el SKILL.md]
  B --> C{¿Falta algún dato?}
  C -- sí --> A
  C -- no --> D[El programa calcula]
  D -- año sin tabla --> E[Rechaza y explica por qué]
  D -- año verificado --> F[Número para que lo revises]
```

La skill de esta página es más pequeña que la `mei-limite` del kit, para que se pueda leer aquí. La completa también trata la apertura a mitad de año y los límites de 2027 en adelante.

## 2. Antes de empezar

- **Python 3** (probado con 3.12, en Linux, el 30/12/2026). Solo biblioteca estándar.
- **Claude Code o Codex**, con tu suscripción. Revisa el precio en el sitio oficial. El programa no gasta IA.
- **La norma abierta en la fuente oficial.** Aquí es la LC 123/2006, art. 18-A: https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm

## 3. El árbol final

```
minha-skill/
├── copiar.sh                        copia la skill a la carpeta de un proyecto
├── skills/limite-mei/
│   ├── SKILL.md                     qué preguntar, qué ejecutar, cuándo detenerse
│   └── scripts/limite.py            el cálculo, con el año en que vale
└── tests/test_limite.py             prueba el cálculo y el rechazo
```

## 4. Pasos

Abre la terminal en una carpeta tuya. En los pasos con prompt, abre Claude Code o Codex dentro de `minha-skill` y pega el texto. ¿Prefieres no usar el prompt? Crea el archivo con el contenido que se muestra, en la ruta indicada.

### Paso 1: crear las carpetas

Objetivo: separar la instrucción, el programa y la prueba. Quién lo hace: 🧠 tú.

```bash
mkdir -p minha-skill/skills/limite-mei/scripts minha-skill/tests && cd minha-skill
```

Verificación: `ls` → `skills  tests`

### Paso 2: escribir la prueba antes del programa

Objetivo: decir qué es correcto antes de que exista el cálculo. Quién lo hace: 🤖 Claude Code o Codex, con tu aprobación.

Prompt:

```
Crea tests/test_limite.py con unittest para la función situacao(ano, receitas), que todavía no existe, en skills/limite-mei/scripts/limite.py. Casos: en 2026 el límite es 81000; 97200 es "excesso até 20%" y 97201 es "excesso acima de 20%"; ingreso negativo, lista vacía, valor con punto de miles ("6.000"), "Infinity" y año distinto de 2026 dan ValueError. No crees el programa todavía.
```

Archivo `tests/test_limite.py`:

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

Verificación: `python3 -m unittest discover -s tests` → `ModuleNotFoundError: No module named 'limite'`. Aquí se espera que falle: el programa todavía no existe.

### Paso 3: escribir el programa

Objetivo: hacer el cálculo y rechazar el año que nadie verificó. Quién lo hace: 🤖 Claude Code o Codex.

Prompt:

```
Crea skills/limite-mei/scripts/limite.py para que las pruebas pasen. Reglas: solo biblioteca estándar; dinero con Decimal, nunca float; la fuente de la regla en el comentario inicial; una constante con los años verificados; error claro y salida distinta de cero cuando la entrada sea inválida.
```

Archivo `skills/limite-mei/scripts/limite.py`:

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

El programa imprime sus mensajes en portugués. Verificación, tres comandos:

```bash
python3 -m unittest discover -s tests                                                    # → OK (3 pruebas)
python3 skills/limite-mei/scripts/limite.py --ano 2026 --receitas "6000;7500;8200"        # → resta: 59300 (cuánto queda)
python3 skills/limite-mei/scripts/limite.py --ano 2027 --receitas "6000"                  # → ERRO: ano 2027 sem limite conferido (año 2027 sin límite verificado)
```

### Paso 4: escribir la instrucción

Objetivo: que la IA sepa cuándo usar el programa y cuándo detenerse. Quién lo hace: 🧠 tú, con la 🤖 IA.

Archivo `skills/limite-mei/SKILL.md`:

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

La `description` ayuda a la IA a decidir si abre la skill. Escribe en ella las palabras que usas en el día a día.

Verificación: `head -2 skills/limite-mei/SKILL.md` → la segunda línea es `name: limite-mei`

### Paso 5: instalar en un proyecto de prueba

Objetivo: usar la skill sin tocar las que ya tienes. Quién lo hace: ⚙️ script.

Archivo `copiar.sh`:

```bash
#!/usr/bin/env bash
# uso: ./copiar.sh CARPETA [claude|codex]   (ATUALIZAR=1 delante reemplaza la copia antigua)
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

Para Codex, agrega `codex` al final: `./copiar.sh ../teste-mei codex`.

Este script es el de tu skill. El `instalar.sh` del kit es otro y tiene otras opciones.

Verificación: la salida es `instalei: limite-mei` (instalé). Ejecútalo de nuevo → `pulei (já existe): limite-mei` (omitido porque ya existe)

### Paso 6: pedir como lo harías en la oficina

Objetivo: ver que la IA encuentra la skill sola. Quién lo hace: 🧠 tú.

```bash
cd ../teste-mei && claude      # o: codex
```

Escribe:

```
Este MEI no es camionero y abrió en 2020. Facturó 6.000, 7.500 y 8.200 de enero a marzo de 2026. ¿Cuánto falta para el límite?
```

Verificación: la respuesta trae R$ 59.300. Pregunta “¿qué comando ejecutaste?”: tiene que citar el `limite.py`. Después pide lo mismo para 2027: tiene que decir que el programa rechazó el año.

## 5. Mantenimiento y programación

No hay nada programado: la skill solo se ejecuta cuando la pides. Lo que tiene vigencia es la tabla. Cuando cambie la norma, vuelve a la carpeta de origen (`cd ../minha-skill`) y:

1. 🧠 Abre la norma en la fuente oficial.
2. 🤖 Cambia la prueba, después el programa y la fecha del comentario inicial.
3. ⚙️ Ejecuta `python3 -m unittest discover -s tests`.
4. ⚙️ Actualiza la copia que usa la IA. En Claude Code: `ATUALIZAR=1 ./copiar.sh ../teste-mei`. En Codex: `ATUALIZAR=1 ./copiar.sh ../teste-mei codex`. Sin esto, sigue con la tabla antigua.
5. 🧠 Revisa un caso a mano antes de usarla con un cliente.

Para dejar de usarla, saca la carpeta de la skill de `.claude/skills` o `.agents/skills`.

## 6. Cuando algo salga mal

Los cinco primeros casos ocurrieron en este kit y están en [FALHAS.md](FALHAS.md).

| Qué apareció | Causa | Corrección |
|---|---|---|
| Una entrada inválida se convertía en resultado | el programa no revisaba lo que recibía | validar antes de calcular, con una prueba para cada rechazo |
| `6.000` se convertía en 6 | el punto de miles se leía como decimal | aceptar solo `6000` o `6000.50` y rechazar lo demás |
| Diferencia de centavos en el INSS (seguro social de Brasil) | los centavos se cortaban solo en el total | seguir la regla de la fuente, tramo por tramo |
| Conciliación lenta o con pareja equivocada | el método no miraba primero la fecha exacta | comparar con la búsqueda de todas las combinaciones en casos pequeños |
| El programa rechazó 2027 y la IA calculó por fuera | el `SKILL.md` no ordenaba detenerse | escribir en el `SKILL.md`: ante `ERRO`, mostrar el mensaje y detenerse |
| La IA respondió sin ejecutar el programa | la `description` puede no tener la palabra que usaste | agrega la palabra y abre una conversación nueva |

## 7. Próximos pasos

- Mira la versión completa en [`skills/mei-limite`](skills/mei-limite) y las pruebas en [`tests/test_scripts.py`](tests/test_scripts.py).
- Cambia la regla: un cálculo con tabla y vigencia cabe en este formato (prueba, programa con vigencia, instrucción).
- Una skill sin cálculo no necesita programa. La [`cobranca-documentos`](skills/cobranca-documentos/SKILL.md) es solo texto.
