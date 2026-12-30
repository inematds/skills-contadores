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
    """Mesmo valor, datas a até `dias`, um para um, com o maior número de pares possível."""
    if dias < 0: raise ValueError("--dias não pode ser negativo")
    grupos = {}
    for lado, lista in enumerate((extrato, razao)):
        for n, x in enumerate(lista): grupos.setdefault(x["valor"], ([], []))[lado].append(n)
    pares, ui, uj = [], set(), set()
    for es, rs in grupos.values():
        es.sort(key=lambda n: extrato[n]["data"]); rs.sort(key=lambda n: razao[n]["data"])
        # programação dinâmica em ordem de data: mais pares primeiro, depois a menor soma de dias
        n, m = len(es), len(rs)
        ant, escolha = [(0, 0)] * (m + 1), [bytearray(m + 1) for _ in range(n + 1)]
        for a in range(1, n + 1):
            atual = [(0, 0)] * (m + 1)
            for b in range(1, m + 1):
                melhor, como = ant[b], 1
                if atual[b-1] > melhor: melhor, como = atual[b-1], 2
                d = abs((razao[rs[b-1]]["data"] - extrato[es[a-1]]["data"]).days)
                if d <= dias and (ant[b-1][0] + 1, ant[b-1][1] - d) > melhor: melhor, como = (ant[b-1][0] + 1, ant[b-1][1] - d), 3
                atual[b], escolha[a][b] = melhor, como
            ant = atual
        a, b = n, m
        while a and b:
            como = escolha[a][b]
            if como == 3:
                a, b = a - 1, b - 1
                pares.append((extrato[es[a]], razao[rs[b]])); ui.add(es[a]); uj.add(rs[b])
            elif como == 2: b -= 1
            else: a -= 1
    return (pares, [e for n, e in enumerate(extrato) if n not in ui], [r for n, r in enumerate(razao) if n not in uj])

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
