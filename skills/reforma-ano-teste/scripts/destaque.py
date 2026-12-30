#!/usr/bin/env python3
"""Destaque de CBS 0,9% e IBS 0,1% no ano de teste (LC 214/2025, arts. 343, 346 e 348)."""
import argparse, re, sys
from datetime import date
from decimal import Decimal as D, ROUND_HALF_UP

def num(v):
    """Só 6000 ou 6000.50: '6.000' viraria 6 sem ninguém perceber."""
    if not re.fullmatch(r"-?\d+(\.\d{1,2})?", str(v).strip()):
        raise ValueError(f"valor '{v}': escreva sem ponto de milhar e com ponto nos centavos, ex.: 6000.50")
    return D(str(v).strip())

def c(v): return v.quantize(D("0.01"), ROUND_HALF_UP)

def destaque(data, base, reducao=0, simples=False):
    base, red = num(base), D(str(reducao))
    if date.fromisoformat(data).year != 2026: raise ValueError("só vale para fatos geradores de 2026")
    if base < 0 or not 0 <= red <= 1: raise ValueError("base >= 0 e redução entre 0 e 1")
    if simples: return {"cbs": D("0.00"), "ibs": D("0.00"), "motivo": "optante do Simples: alíquotas de teste não se aplicam"}
    f = base * (1 - red)
    return {"cbs": c(f * D("0.009")), "ibs": c(f * D("0.001")),
            "motivo": "valor de teste; recolhimento dispensado para quem cumpre as obrigações acessórias (art. 348, § 1º)"}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", required=True, help="AAAA-MM-DD do fato gerador")
    p.add_argument("--base", required=True)
    p.add_argument("--reducao", default="0", help="redução de alíquota do regime diferenciado, ex.: 0.6")
    p.add_argument("--simples", action="store_true")
    a = p.parse_args()
    try: r = destaque(a.data, a.base, a.reducao, a.simples)
    except (ValueError, ArithmeticError) as e: sys.exit(f"ERRO: {e}")
    print("Não vale para combustíveis e biocombustíveis do regime específico (arts. 172 a 180). Confira base e classificação nas notas técnicas do documento fiscal.")
    print(f"CBS: R$ {r['cbs']}\nIBS: R$ {r['ibs']}\n{r['motivo']}")

if __name__ == "__main__": main()
