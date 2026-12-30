#!/usr/bin/env python3
"""INSS e IRRF mensais do empregado, 2026.
INSS: Portaria Interministerial MPS/MF 13/2026. IRRF: tabelas da Receita Federal 2026 (Lei 15.191/2025 e Lei 15.270/2025)."""
import argparse, sys
import re
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_DOWN

VALIDO = ("2026-01", "2026-12")
INSS = [("1621.00","0.075"),("2902.84","0.09"),("4354.27","0.12"),("8475.55","0.14")]
IRRF = [("2428.80","0","0"),("2826.65","0.075","182.16"),("3751.05","0.15","394.16"),
        ("4664.68","0.225","675.49"),(None,"0.275","908.73")]
DEPENDENTE, SIMPLIFICADO = D("189.59"), D("607.20")

def num(v):
    """Só 6000 ou 6000.50: '6.000' viraria 6 sem ninguém perceber."""
    if not re.fullmatch(r"-?\d+(\.\d{1,2})?", str(v).strip()):
        raise ValueError(f"valor '{v}': escreva sem ponto de milhar e com ponto nos centavos, ex.: 6000.50")
    return D(str(v).strip())

def c(v, modo=ROUND_HALF_UP): return v.quantize(D("0.01"), modo)

def inss(salario):
    total, piso = D(0), D(0)
    for teto, aliq in INSS:
        faixa = min(salario, D(teto)) - piso
        if faixa <= 0: break
        total += c(faixa * D(aliq), ROUND_DOWN); piso = D(teto)  # trunca faixa a faixa
    return total

def calcular(competencia, bruto, dependentes=0, pensao=0, pagamento=None):
    """competencia rege o INSS; pagamento (mês em que se paga) rege o IRRF."""
    pagamento = pagamento or competencia
    bruto, pensao = num(bruto), num(pensao)
    for m in (competencia, pagamento):
        if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", m): raise ValueError("mês no formato AAAA-MM")
    if not VALIDO[0] <= pagamento <= VALIDO[1]:
        raise ValueError(f"pagamento em {pagamento}: a tabela do IRRF conferida é a de 2026")
    if not VALIDO[0] <= competencia <= VALIDO[1]:
        raise ValueError(f"competência {competencia} fora da validade das tabelas ({VALIDO[0]} a {VALIDO[1]})")
    if bruto < 0 or pensao < 0 or dependentes < 0: raise ValueError("valores não podem ser negativos")
    v_inss = inss(bruto)
    legais = v_inss + DEPENDENTE * dependentes + pensao
    deducao = max(legais, SIMPLIFICADO)
    base = max(bruto - deducao, D(0))
    for teto, aliq, ded in IRRF:
        if teto is None or base <= D(teto): break
    cheio = max(c(base * D(aliq) - D(ded)), D(0))
    if bruto <= 5000: reducao = min(D("312.89"), cheio)
    elif bruto <= 7350: reducao = min(c(D("978.62") - D("0.133145") * bruto), cheio)
    else: reducao = D(0)
    irrf = cheio - max(reducao, D(0))
    dispensado = D(0) < irrf <= 10  # Lei 9.430/1996, art. 67
    if dispensado: irrf = D("0.00")
    if bruto - v_inss - irrf - pensao < 0: raise ValueError("pensão maior que o salário disponível: confira")
    return {"inss": v_inss, "deducao": c(deducao), "simplificado": SIMPLIFICADO > legais, "base": c(base),
            "irrf_tabela": cheio, "reducao": reducao, "irrf": irrf, "dispensado": dispensado, "liquido": c(bruto - v_inss - irrf - pensao)}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--competencia", required=True, help="AAAA-MM")
    p.add_argument("--pagamento", required=True, help="AAAA-MM em que o salário é pago (rege o IRRF)")
    p.add_argument("--bruto", required=True)
    p.add_argument("--dependentes", type=int, default=0)
    p.add_argument("--pensao", default="0")
    a = p.parse_args()
    try: r = calcular(a.competencia, a.bruto, a.dependentes, a.pensao, a.pagamento)
    except (ValueError, ArithmeticError) as e: sys.exit(f"ERRO: {e}")
    print(f"INSS: R$ {r['inss']}")
    print(f"Dedução usada ({'simplificada' if r['simplificado'] else 'legal'}): R$ {r['deducao']}")
    print(f"Base do IRRF: R$ {r['base']}")
    print(f"IRRF pela tabela: R$ {r['irrf_tabela']}  redução da Lei 15.270: R$ {r['reducao']}")
    print(f"IRRF: R$ {r['irrf']}")
    if r['dispensado']: print("IRRF de até R$ 10,00: retenção dispensada (Lei 9.430/1996, art. 67)")
    print(f"Líquido (sem outros descontos): R$ {r['liquido']}")
    print("Rascunho para conferência. Só salário mensal de empregado; 13º e férias têm cálculo separado.")

if __name__ == "__main__": main()
