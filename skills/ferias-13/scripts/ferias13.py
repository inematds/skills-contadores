#!/usr/bin/env python3
"""Valores BRUTOS de férias (CF art. 7º XVII; CLT arts. 130 e 143) e 13º (Lei 4.090/1962). Sem INSS/IRRF."""
import argparse, re, sys
from decimal import Decimal as D, ROUND_HALF_UP

def num(v):
    """Só 6000 ou 6000.50: '6.000' viraria 6 sem ninguém perceber."""
    if not re.fullmatch(r"-?\d+(\.\d{1,2})?", str(v).strip()):
        raise ValueError(f"valor '{v}': escreva sem ponto de milhar e com ponto nos centavos, ex.: 6000.50")
    return D(str(v).strip())

def c(v): return v.quantize(D("0.01"), ROUND_HALF_UP)

def decimo(salario, meses):
    if num(salario) < 0: raise ValueError("salário não pode ser negativo")
    if not 0 <= meses <= 12: raise ValueError("meses deve ser de 0 a 12 (mês com 15 dias ou mais conta)")
    return c(num(salario) * meses / 12)

def dias_direito(faltas):
    if faltas < 0: raise ValueError("faltas não pode ser negativo")
    for limite, dias in ((5,30),(14,24),(23,18),(32,12)):
        if faltas <= limite: return dias
    return 0

def ferias(salario, faltas=0, abono=False):
    s, dias = num(salario), dias_direito(faltas)
    if s < 0: raise ValueError("salário não pode ser negativo")
    vendidos = dias // 3 if abono else 0
    gozo = c(s * (dias - vendidos) / 30); terco = c(gozo / 3)
    v_abono = c(s * vendidos / 30); terco_abono = c(v_abono / 3)
    return {"dias": dias, "gozo": gozo, "terco": terco, "abono": v_abono, "terco_abono": terco_abono,
            "total": gozo + terco + v_abono + terco_abono}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("tipo", choices=["ferias","13"])
    p.add_argument("--salario", required=True, help="salário mais médias de variáveis")
    p.add_argument("--meses", type=int, default=12)
    p.add_argument("--faltas", type=int, default=0)
    p.add_argument("--abono", action="store_true", help="vender 1/3 das férias")
    a = p.parse_args()
    try:
        if a.tipo == "13":
            v = decimo(a.salario, a.meses)
            print(f"13º bruto ({a.meses}/12): R$ {v}\nO adiantamento (1ª parcela) tem outra base e não é calculado aqui.")
        else:
            for k, v in ferias(a.salario, a.faltas, a.abono).items(): print(f"{k}: {v}")
    except (ValueError, ArithmeticError) as e: sys.exit(f"ERRO: {e}")
    print("Valores brutos. INSS, IRRF e FGTS não estão calculados aqui. Confira a convenção coletiva.")

if __name__ == "__main__": main()
