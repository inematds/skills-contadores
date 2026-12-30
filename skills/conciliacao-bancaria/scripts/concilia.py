#!/usr/bin/env python3
"""Concilia extrato x razão (CSV com cabeçalho data;valor;historico). Só leitura."""
import argparse, csv, sys
from datetime import date, datetime
from decimal import Decimal as D

def valor(t):
    t = t.strip().replace("R$", "").replace(" ", "")
    if "," in t: t = t.replace(".", "").replace(",", ".")
    elif t.count(".") > 1 or (t.count(".") == 1 and len(t.split(".")[1]) == 3):
        raise ValueError(f"valor ambíguo '{t}': use vírgula nos centavos")
    return D(t)

def dia(t):
    for f in ("%d/%m/%Y", "%Y-%m-%d"):
        try: return datetime.strptime(t.strip(), f).date()
        except ValueError: pass
    raise ValueError(f"data inválida: {t}")

def ler(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f, delimiter=";")
        if not r.fieldnames or not {"data","valor"} <= set(r.fieldnames):
            raise ValueError(f"{caminho}: cabeçalho precisa ter data;valor;historico")
        return [{"data": dia(x["data"]), "valor": valor(x["valor"]), "historico": x.get("historico") or ""} for x in r]

def conciliar(extrato, razao, dias=2):
    """Par = mesmo valor e datas a até `dias`. Pareia primeiro as datas mais próximas, um para um."""
    cand = sorted((abs((e["data"]-r["data"]).days), i, j) for i, e in enumerate(extrato)
                  for j, r in enumerate(razao) if e["valor"] == r["valor"] and abs((e["data"]-r["data"]).days) <= dias)
    ui, uj, pares = set(), set(), []
    for _, i, j in cand:
        if i not in ui and j not in uj: ui.add(i); uj.add(j); pares.append((extrato[i], razao[j]))
    return (pares, [e for i, e in enumerate(extrato) if i not in ui], [r for j, r in enumerate(razao) if j not in uj])

def main():
    p = argparse.ArgumentParser()
    p.add_argument("extrato"); p.add_argument("razao"); p.add_argument("--dias", type=int, default=2)
    a = p.parse_args()
    try: pares, so_e, so_r = conciliar(ler(a.extrato), ler(a.razao), a.dias)
    except (ValueError, ArithmeticError, OSError) as e: sys.exit(f"ERRO: {e}")
    print(f"Conciliados: {len(pares)}")
    for nome, lista in (("Só no extrato", so_e), ("Só no razão", so_r)):
        print(f"\n{nome}: {len(lista)} (soma {sum((x['valor'] for x in lista), D(0))})")
        for x in lista: print(f"  {x['data']:%d/%m/%Y}  {x['valor']}  {x['historico']}")
    print("\nPar por valor e data não prova que é o mesmo fato: confira os históricos dos valores repetidos.")

if __name__ == "__main__": main()
