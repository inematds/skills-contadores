#!/usr/bin/env python3
"""DAS do Simples Nacional. Tabelas: LC 123/2006, Anexos I a V (redação LC 155/2016)."""
import argparse, sys
import re
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_DOWN

VALIDO = ("2018-01", "2026-12")  # a LC 214/2025 muda os anexos a partir de 2027
TETOS = [180000, 360000, 720000, 1800000, 3600000, 4800000]
ANEXOS = {  # (alíquota nominal %, parcela a deduzir) por faixa
    "I":   [("4",0),("7.3",5940),("9.5",13860),("10.7",22500),("14.3",87300),("19",378000)],
    "II":  [("4.5",0),("7.8",5940),("10",13860),("11.2",22500),("14.7",85500),("30",720000)],
    "III": [("6",0),("11.2",9360),("13.5",17640),("16",35640),("21",125640),("33",648000)],
    "IV":  [("4.5",0),("9",8100),("10.2",12420),("14",39780),("22",183780),("33",828000)],
    "V":   [("15.5",0),("18",4500),("19.5",9900),("20.5",17100),("23",62100),("30.5",540000)],
}

def num(v):
    """Só 6000 ou 6000.50: '6.000' viraria 6 sem ninguém perceber."""
    if not re.fullmatch(r"-?\d+(\.\d{1,2})?", str(v).strip()):
        raise ValueError(f"valor '{v}': escreva sem ponto de milhar e com ponto nos centavos, ex.: 6000.50")
    return D(str(v).strip())

def calcular(competencia, rbt12, receita, anexo=None, folha12=None):
    """folha12 só se a atividade for sujeita ao fator R; nesse caso não informe anexo."""
    rbt12, receita = num(rbt12), num(receita)
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", competencia):
        raise ValueError("competência no formato AAAA-MM")
    if not VALIDO[0] <= competencia <= VALIDO[1]:
        raise ValueError(f"competência {competencia} fora da validade das tabelas ({VALIDO[0]} a {VALIDO[1]})")
    if receita < 0 or rbt12 < 0:
        raise ValueError("receita e RBT12 não podem ser negativos")
    if rbt12 > 3600000:
        raise ValueError("RBT12 acima de R$ 3.600.000: este script não calcula. O tratamento do ICMS e do ISS depende da receita acumulada no ano; confira o sublimite no PGDAS-D")
    fator_r = None
    if folha12 is not None:
        if anexo: raise ValueError("informe o anexo OU a folha (fator R), não os dois")
        if rbt12 == 0: raise ValueError("fator R com RBT12 zero segue regra de início de atividade; calcule à parte")
        folha = num(folha12)
        if folha < 0: raise ValueError("folha não pode ser negativa")
        fator_r = D("0.01") if folha == 0 else folha / rbt12
        anexo = "III" if fator_r >= D("0.28") else "V"
    if anexo not in ANEXOS:
        raise ValueError("anexo deve ser I, II, III, IV ou V")
    faixa = next(i for i, t in enumerate(TETOS) if rbt12 <= t)
    nominal, deduzir = D(ANEXOS[anexo][faixa][0]) / 100, D(ANEXOS[anexo][faixa][1])
    efetiva = nominal if rbt12 == 0 else (rbt12 * nominal - deduzir) / rbt12
    return {"anexo": anexo, "faixa": faixa + 1, "nominal": nominal, "deduzir": deduzir,
            "efetiva": efetiva, "fator_r": fator_r,
            "das": (receita * efetiva).quantize(D("0.01"), ROUND_HALF_UP)}

def main():
    p = argparse.ArgumentParser(description="Calcula o DAS de uma receita.")
    p.add_argument("--competencia", required=True, help="AAAA-MM")
    p.add_argument("--rbt12", required=True, help="receita bruta dos 12 meses anteriores, ex.: 720000.00")
    p.add_argument("--receita", required=True, help="receita do mês nesse anexo")
    p.add_argument("--anexo", choices=list(ANEXOS))
    p.add_argument("--folha12", help="folha de 12 meses, só para atividade sujeita ao fator R")
    a = p.parse_args()
    try:
        r = calcular(a.competencia, a.rbt12, a.receita, a.anexo, a.folha12)
    except (ValueError, ArithmeticError) as e:
        sys.exit(f"ERRO: {e}")
    if r["fator_r"] is not None: print(f"Fator R: {(r['fator_r']*100).quantize(D('0.01'), ROUND_DOWN)}%")
    print(f"Anexo {r['anexo']}, faixa {r['faixa']}: nominal {r['nominal']*100:.2f}%, a deduzir {r['deduzir']:.2f}")
    print(f"Alíquota efetiva: {r['efetiva']*100:.4f}%")
    print(f"DAS: R$ {r['das']:.2f}")
    print("Rascunho. Não considera ST, monofásico, ISS retido, locação de bens móveis (sai sem o ISS), exportação, sublimite pela receita do ano nem início de atividade. Confira no PGDAS-D.")

if __name__ == "__main__": main()
