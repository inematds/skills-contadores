#!/usr/bin/env python3
"""Concilia extrato x razão (CSV com cabeçalho data;valor;historico). Só leitura."""
import argparse, csv, re, sys
from datetime import date, datetime
from decimal import Decimal as D

def valor(t):
    t = t.strip().replace("R$", "").replace(" ", "")
    if "," in t:
        if not re.fullmatch(r"-?(\d+|\d{1,3}(\.\d{3})+),\d{1,2}", t): raise ValueError(f"valor inválido '{t}'")
        t = t.replace(".", "").replace(",", ".")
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
    """Mesmo valor, datas a até `dias`, um para um. Faz o maior número de pares possível, preferindo datas próximas."""
    if dias < 0: raise ValueError("--dias não pode ser negativo")
    cand = [sorted((j for j, r in enumerate(razao) if e["valor"] == r["valor"] and abs((e["data"]-r["data"]).days) <= dias),
                   key=lambda j, e=e: abs((e["data"]-razao[j]["data"]).days)) for e in extrato]
    dono = {}
    def tenta(i, visto):
        for j in cand[i]:
            if j in visto: continue
            visto.add(j)
            if j not in dono or tenta(dono[j], visto): dono[j] = i; return True
        return False
    for i in sorted(range(len(extrato)), key=lambda i: extrato[i]["data"]): tenta(i, set())
    pares = [(extrato[i], razao[j]) for j, i in dono.items()]
    ui = set(dono.values())
    return (pares, [e for i, e in enumerate(extrato) if i not in ui], [r for j, r in enumerate(razao) if j not in dono])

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
