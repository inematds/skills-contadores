# Skills para contadores de Brasil

[![Skills para contadores de Brasil: deja de rehacer la cuenta que la IA hizo de memoria](guia/assets/banner-es.jpg)](https://inematds.github.io/skills-contadores/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

**Pide la cuenta a la IA y recibe el número calculado por un programa, no de memoria.** 9 skills para Claude Code y Codex, para la rutina de un despacho contable brasileño.

## 📖 Guía de uso

Paso a paso en lenguaje sencillo: **https://inematds.github.io/skills-contadores/guia/es/**

¿Quieres crear tu propia skill con programa y prueba? Sigue el **[playbook, de la carpeta vacía al resultado](PLAYBOOK.es.md)**.

## Qué es

Un conjunto de instrucciones listas (skills) que enseña a tu IA a hacer tareas del despacho: DAS del Simples, INSS e IRRF de la nómina, vacaciones y aguinaldo (13º), límite del MEI, conciliación bancaria, desglose de CBS/IBS, cierre del mes, solicitud de documentos y respuesta a requerimientos fiscales. Donde hay cálculos, un programa en Python los hace y se niega a usar una tabla vencida. Es gratuito, no es oficial y no sustituye al contador.

**Siglas:** DAS es la guía única de pago del Simples Nacional (régimen tributario simplificado); MEI, el microemprendedor individual; INSS, la seguridad social; IRRF, el impuesto sobre la renta retenido en la nómina; CBS e IBS, los nuevos tributos de la reforma.

## Pídeselo a tu IA

```
Lee el README de https://github.com/inematds/skills-contadores y dime qué hace cada skill, qué no cubre y qué necesito tener a mano. Solo después de que te diga que sí, descarga el kit, ejecuta las pruebas e instala las skills, sin borrar ninguna que ya tenga.
```

## Cuánto cuesta

El kit es gratuito. Necesitas una suscripción a Claude Code o a Codex (consulta el precio en el sitio oficial) y Python 3. Los programas se ejecutan en tu máquina; lo que escribes a la IA sigue su política de privacidad, así que antes quita los datos innecesarios del cliente.

## Qué incluye el kit

Este kit sirve para que la IA no haga las cuentas de memoria y para dejar el rastro que el contador pueda revisar. Recibes:

| Skill | Para qué sirve | Programa |
|---|---|---|
| `simples-nacional-das` | DAS por anexo, tasa efectiva y factor R | sí |
| `folha-inss-irrf` | INSS, IRRF y neto de 2026 | sí |
| `ferias-13` | vacaciones y aguinaldo (13º) brutos | sí |
| `mei-limite` | cuánto falta para el límite del MEI | sí |
| `conciliacao-bancaria` | estado de cuenta vs. libro mayor | sí |
| `reforma-ano-teste` | desglose de CBS/IBS de 2026 | sí |
| `fechamento-mensal` | guion del cierre | no |
| `cobranca-documentos` | mensaje al cliente | no |
| `resposta-intimacao` | ficha, plazo, pruebas y borrador | no |

También incluye: instalador, 25 pruebas de los programas y el [playbook](PLAYBOOK.es.md) para crear tu propia skill.

## Vigencia de las tablas

Verificadas en las fuentes oficiales el 30/12/2026. Cada `SKILL.md` cita la suya.

| Cálculo | Vale para |
|---|---|
| INSS | períodos de 2026 |
| IRRF | pagos hechos en 2026 |
| DAS | períodos hasta 12/2026 (la LC 214/2025 cambia los anexos en 2027) |
| Límite del MEI | 2026; 2027 y 2028 en adelante por la LC 238/2026, condicionada a la previsión en el presupuesto (art. 3º) |
| CBS/IBS de prueba | solo 2026 |

## Límites

El DAS no contempla alquiler de bienes muebles, ST (sustitución tributaria), monofásico (impuesto cobrado una sola vez en la cadena), ISS (impuesto sobre servicios) retenido, exportación, inicio de actividad ni RBT12 (ingresos brutos de los últimos 12 meses) por encima de R$ 3,6 millones. La nómina no contempla 13º, vacaciones, liquidación por terminación laboral ni pró-labore (remuneración de los socios). Cuando el programa se niega, la skill ordena a la IA detenerse, pero una IA puede desobedecer: un número que no salió del programa no sirve. Todo resultado es un borrador: revísalo en el sistema oficial antes de transmitir o pagar.

---

## Instalación técnica

```bash
git clone https://github.com/inematds/skills-contadores && cd skills-contadores
./instalar.sh                      # Claude Code (~/.claude/skills)
./instalar.sh --codex              # Codex (~/.agents/skills)
./instalar.sh --projeto=../cliente # solo en una carpeta
python3 -m unittest discover -s tests
```

Cada skill es una carpeta en `skills/` con `SKILL.md` y, cuando hay cálculos, `scripts/`. Solo usa la biblioteca estándar de Python.

## El proceso, de principio a fin

1. ⚙️ `./instalar.sh`: copia las skills.
2. 🧠 Pide la tarea en portugués, con los datos del cliente.
3. 🤖 La IA elige la skill y ejecuta el programa.
4. 🧠 El contador verifica en la fuente oficial y firma.
5. 🤖 Quien mantiene el kit: cuando cambie una norma, actualizar el programa, la prueba, la fecha de vigencia y este README en el mismo commit.
