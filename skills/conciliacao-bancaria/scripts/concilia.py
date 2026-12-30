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

def _em_ordem(extrato, razao, es, rs, dias):
    """es e rs ordenados por data. Janela de mesma largura: parear em ordem dá o máximo de pares."""
    pares, a, b = [], 0, 0
    while a < len(es) and b < len(rs):
        d = (razao[rs[b]]["data"] - extrato[es[a]]["data"]).days
        if d < -dias: b += 1
        elif d > dias: a += 1
        else: pares.append((es[a], rs[b])); a += 1; b += 1
    return pares

def conciliar(extrato, razao, dias=2):
    """Mesmo valor, datas a até `dias`, um para um. Primeiro o maior número de pares; depois, a data exata."""
    if dias < 0: raise ValueError("--dias não pode ser negativo")
    grupos = {}
    for lado, lista in enumerate((extrato, razao)):
        for n, x in enumerate(lista): grupos.setdefault(x["valor"], ([], []))[lado].append(n)
    indices = []
    for es, rs in grupos.values():
        es.sort(key=lambda n: extrato[n]["data"]); rs.sort(key=lambda n: razao[n]["data"])
        total = len(_em_ordem(extrato, razao, es, rs, dias))
        por_dia = ({}, {})
        for n in es: por_dia[0].setdefault(extrato[n]["data"], []).append(n)
        for n in rs: por_dia[1].setdefault(razao[n]["data"], []).append(n)
        fixos = []
        for data in sorted(set(por_dia[0]) & set(por_dia[1])):
            a, b = por_dia[0][data], por_dia[1][data]
            baixo, alto = 0, min(len(a), len(b))  # quantos pares desta data cabem sem perder par no total
            while baixo < alto:
                k = (baixo + alto + 1) // 2
                fora_a, fora_b = set(a[:k]), set(b[:k])
                resto = _em_ordem(extrato, razao, [n for n in es if n not in fora_a], [n for n in rs if n not in fora_b], dias)
                if len(fixos) + k + len(resto) == total: baixo = k
                else: alto = k - 1
            fixos += list(zip(a[:baixo], b[:baixo]))
            es = [n for n in es if n not in set(a[:baixo])]; rs = [n for n in rs if n not in set(b[:baixo])]
        indices += fixos + _em_ordem(extrato, razao, es, rs, dias)
    ui, uj = {a for a, _ in indices}, {b for _, b in indices}
    return ([(extrato[a], razao[b]) for a, b in indices],
            [e for n, e in enumerate(extrato) if n not in ui], [r for n, r in enumerate(razao) if n not in uj])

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
