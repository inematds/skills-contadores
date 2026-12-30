#!/usr/bin/env python3
"""Acompanha o limite de receita do MEI. LC 123/2006 art. 18-A; LC 238/2026 (2027 e 2028)."""
import argparse, sys
from decimal import Decimal as D, ROUND_HALF_UP

def limite_anual(ano):
    if ano < 2018: raise ValueError("ano anterior às regras usadas aqui")
    if ano <= 2026: return D("81000")
    if ano == 2027: return D("110000")
    return D("140000")

def c(v): return v.quantize(D("0.01"), ROUND_HALF_UP)

def situacao(ano, receitas, inicio=1):
    """receitas: valores mensais a partir do mês de início, em ordem. inicio: mês de abertura no ano (1 se já existia)."""
    rec = [D(str(x)) for x in receitas]
    if not 1 <= inicio <= 12: raise ValueError("início deve ser de 1 a 12")
    meses = 13 - inicio
    if not rec or len(rec) > meses: raise ValueError(f"informe de 1 a {meses} meses de receita")
    if any(x < 0 for x in rec): raise ValueError("receita negativa")
    lim = limite_anual(ano) if inicio == 1 else c(limite_anual(ano) * meses / 12)
    soma = sum(rec); proj = c(soma / len(rec) * meses)
    def classe(v):
        if v <= lim: return "dentro"
        return "excesso até 20%" if v <= lim * D("1.2") else "excesso acima de 20%"
    return {"limite": lim, "acumulado": soma, "resta": lim - soma, "projecao": proj,
            "hoje": classe(soma), "no_ano": classe(proj)}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ano", type=int, required=True)
    p.add_argument("--receitas", required=True, help="meses separados por ; ex.: 6000;7500.50")
    p.add_argument("--inicio", type=int, default=1, help="mês de abertura, se abriu nesse ano")
    a = p.parse_args()
    try: r = situacao(a.ano, a.receitas.split(";"), a.inicio)
    except (ValueError, ArithmeticError) as e: sys.exit(f"ERRO: {e}")
    for k, v in r.items(): print(f"{k}: {v}")
    print("Excesso até 20%: sai do MEI no ano seguinte. Acima de 20%: efeito retroativo (janeiro ou abertura).")
    if a.ano >= 2027: print("LC 238/2026: confira o texto vigente e a regulamentação do CGSN antes de orientar o cliente.")

if __name__ == "__main__": main()
