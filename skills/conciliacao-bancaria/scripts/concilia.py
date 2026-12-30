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

def _fluxo(qe, qr, dias):
    """Fluxo máximo de custo mínimo entre datas (qe/qr: data -> quantidade). Devolve {(data_e, data_r): pares}.
    Custo por par: data diferente pesa mais que qualquer soma de dias; assim, data exata vem antes."""
    de, dr = sorted(qe), sorted(qr)
    fim = len(de) + len(dr) + 1
    g = [[] for _ in range(fim + 1)]
    def aresta(u, v, cap, custo):
        g[u].append([v, cap, custo, len(g[v])]); g[v].append([u, 0, -custo, len(g[u]) - 1])
        return g[u][-1]
    for i, d in enumerate(de): aresta(0, 1 + i, qe[d], 0)
    for j, d in enumerate(dr): aresta(1 + len(de) + j, fim, qr[d], 0)
    ligas = []
    for i, x in enumerate(de):
        for j, y in enumerate(dr):
            d = abs((x - y).days)
            if d <= dias:
                cap = min(qe[x], qr[y])
                ligas.append((x, y, cap, aresta(1 + i, 1 + len(de) + j, cap, d + (10**9 if d else 0))))
    while True:
        custo, veio, fila, na_fila = {0: 0}, {}, [0], {0}
        for u in fila:  # caminho mais barato (Bellman-Ford com fila)
            na_fila.discard(u)
            for a in g[u]:
                if a[1] and custo[u] + a[2] < custo.get(a[0], float("inf")):
                    custo[a[0]], veio[a[0]] = custo[u] + a[2], (u, a)
                    if a[0] not in na_fila: fila.append(a[0]); na_fila.add(a[0])
        if fim not in custo: break
        caminho, v = [], fim
        while v: u, a = veio[v]; caminho.append(a); v = u
        f = min(a[1] for a in caminho)
        for a in caminho: a[1] -= f; g[a[0]][a[3]][1] += f
    return {(x, y): cap - a[1] for x, y, cap, a in ligas if cap > a[1]}

def conciliar(extrato, razao, dias=2):
    """Mesmo valor, datas a até `dias`, um para um. Máximo de pares; entre eles, o máximo de datas exatas."""
    if dias < 0: raise ValueError("--dias não pode ser negativo")
    grupos = {}
    for lado, lista in enumerate((extrato, razao)):
        for n, x in enumerate(lista): grupos.setdefault(x["valor"], ({}, {}))[lado].setdefault(x["data"], []).append(n)
    indices = []
    for es, rs in grupos.values():
        usar = _fluxo({d: len(v) for d, v in es.items()}, {d: len(v) for d, v in rs.items()}, dias)
        for (x, y), k in sorted(usar.items()):
            indices += [(es[x].pop(), rs[y].pop()) for _ in range(k)]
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
