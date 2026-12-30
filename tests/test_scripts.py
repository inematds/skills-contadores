import sys, unittest
from decimal import Decimal as D
from pathlib import Path
for s in Path(__file__).resolve().parents[1].glob("skills/*/scripts"): sys.path.insert(0, str(s))
from das import calcular
from folha import calcular as folha, inss
from ferias13 import decimo, ferias
from mei import situacao
from destaque import destaque
from concilia import conciliar, valor, dia

class Das(unittest.TestCase):
    def test_primeira_faixa(self):
        self.assertEqual(calcular("2026-12", 180000, 10000, "I")["das"], D("400.00"))
    def test_efetiva_com_deducao(self):  # (720000*9,5% - 13860)/720000 = 7,575%
        self.assertEqual(calcular("2026-05", 720000, 100000, "I")["das"], D("7575.00"))
    def test_fator_r(self):
        self.assertEqual(calcular("2026-01", 500000, 1000, folha12=140000)["anexo"], "III")
        self.assertEqual(calcular("2026-01", 500000, 1000, folha12=139999)["anexo"], "V")
    def test_recusa(self):
        for args in (("2027-01",100000,1,"I"), ("2026-01",3600001,1,"I"), ("2026-01",1,1,"VI")):
            with self.assertRaises(ValueError): calcular(*args)

class Folha(unittest.TestCase):
    def test_inss_teto(self):
        self.assertEqual(inss(D("20000")), D("988.07"))
    def test_isento_ate_5000(self):
        self.assertEqual(folha("2026-12", 5000)["irrf"], D("0"))
    def test_sem_reducao_acima_7350(self):  # base 8000-921.50 = 7078.50
        r = folha("2026-12", 8000)
        self.assertEqual((r["reducao"], r["irrf"]), (D(0), D("1037.86")))
    def test_faixa_com_reducao(self):
        r = folha("2026-12", 6000)
        self.assertEqual(r["reducao"], D("179.75"))
        self.assertEqual(r["irrf"], r["irrf_tabela"] - D("179.75"))
    def test_recusa_2027(self):
        with self.assertRaises(ValueError): folha("2027-01", 3000)

class Ferias13(unittest.TestCase):
    def test_13(self): self.assertEqual(decimo(3000, 7), D("1750.00"))
    def test_ferias(self):
        self.assertEqual(ferias(3000)["total"], D("4000.00"))
        self.assertEqual(ferias(3000, abono=True)["total"], D("4000.00"))
        self.assertEqual(ferias(3000, faltas=6)["dias"], 24)

class Mei(unittest.TestCase):
    def test_limites(self):
        for ano, lim in ((2026,81000),(2027,110000),(2028,140000)):
            self.assertEqual(situacao(ano, [1000])["limite"], lim)
    def test_classes(self):
        self.assertEqual(situacao(2026, [97200])["hoje"], "excesso até 20%")
        self.assertEqual(situacao(2026, [97201])["hoje"], "excesso acima de 20%")
    def test_proporcional(self):
        self.assertEqual(situacao(2026, [100], abertura=7)["limite"], D("40500.00"))
        self.assertEqual(situacao(2027, [100], abertura=7)["limite"], D("55000.02"))

class Reforma(unittest.TestCase):
    def test_destaque(self):
        r = destaque("2026-12-31", 1000)
        self.assertEqual((r["cbs"], r["ibs"]), (D("9.00"), D("1.00")))
        self.assertEqual(destaque("2026-01-01", 1000, simples=True)["cbs"], D("0"))
        with self.assertRaises(ValueError): destaque("2027-01-01", 1000)

class Concilia(unittest.TestCase):
    def test_pares(self):
        x = lambda d, v: {"data": dia(d), "valor": valor(v), "historico": ""}
        pares, so_e, so_r = conciliar([x("01/12/2026","100,00"), x("10/12/2026","100,00")],
                                      [x("11/12/2026","100,00"), x("20/12/2026","5,00")])
        self.assertEqual((len(pares), so_e[0]["data"].day, len(so_r)), (1, 1, 1))
    def test_valor(self):
        self.assertEqual(valor("R$ 1.234,56"), D("1234.56"))
        with self.assertRaises(ValueError): valor("1.234")

class Revisao(unittest.TestCase):
    def test_entradas_invalidas(self):
        for f in (lambda: calcular("2026-00",1,1,"I"), lambda: folha("2026-010",1), lambda: destaque("2026-99-99",1),
                  lambda: ferias(-1), lambda: valor("1.2,34"), lambda: conciliar([],[],-1),
                  lambda: calcular("2026-01",100,1,folha12=-1), lambda: folha("2026-12",6000,pensao=7000),
                  lambda: folha("2026-12",3000,pagamento="2027-01")):
            with self.assertRaises(ValueError): f()
    def test_ponto_de_milhar_e_infinito(self):
        for v in ("6.000", "6.000,50", "6000,50", "Infinity", "NaN", ""):
            for f in (lambda: calcular("2026-01", v, 1, "I"), lambda: calcular("2026-01", 1, v, "I"), lambda: calcular("2026-01", 9, 1, folha12=v),
                      lambda: folha("2026-12", v), lambda: folha("2026-12", 6000, pensao=v), lambda: ferias(v), lambda: decimo(v, 7),
                      lambda: situacao(2026, [v]), lambda: destaque("2026-12-01", v)):
                with self.assertRaises(ValueError): f()
        self.assertEqual(situacao(2026, ["6000.50"])["acumulado"], D("6000.50"))
    def test_irrf_ate_10_dispensado(self):
        r = folha("2026-12", 5010)
        self.assertEqual((r["irrf"], r["dispensado"]), (D(0), True))
    def test_muitos_iguais_e_abertura_zero(self):
        x = {"data": dia("01/12/2026"), "valor": D(100), "historico": ""}
        self.assertEqual(len(conciliar([x]*50000, [x]*50000)[0]), 50000)
        with self.assertRaises(ValueError): situacao(2026, [1], abertura=0)
    def test_prefere_data_exata(self):
        x = lambda d: {"data": dia(d), "valor": D(100), "historico": ""}
        pares = conciliar([x("03/12/2026")], [x("01/12/2026"), x("03/12/2026")])[0]
        self.assertEqual(pares[0][1]["data"].day, 3)
    def test_data_exata_com_somas_iguais(self):
        x = lambda d: {"data": dia(d), "valor": D(100), "historico": ""}
        pares = conciliar([x("01/12/2026"), x("02/12/2026")], [x("02/12/2026"), x("03/12/2026")])[0]
        self.assertIn((2, 2), [(e["data"].day, r["data"].day) for e, r in pares]); self.assertEqual(len(pares), 2)
    def test_igual_a_busca_exaustiva(self):
        import itertools, random
        from datetime import date
        random.seed(1)
        def melhor(e, r, janela, i=0, usados=frozenset()):
            if i == len(e): return (0, 0)
            res = melhor(e, r, janela, i+1, usados)
            for j, x in enumerate(r):
                d = abs((e[i]["data"] - x["data"]).days)
                if j not in usados and d <= janela:
                    n, k = melhor(e, r, janela, i+1, usados | {j})
                    res = max(res, (n+1, k + (d == 0)))
            return res
        for _ in range(500):
            janela = random.randint(0, 3)
            e, r = ([{"data": date(2026, 12, random.randint(1, 9)), "valor": D(1)} for _ in range(random.randint(0, 7))] for _ in "er")
            pares = conciliar(e, r, janela)[0]
            self.assertEqual((len(pares), sum(a["data"] == b["data"] for a, b in pares)), melhor(e, r, janela))
    def test_maximo_de_pares(self):
        x = lambda d: {"data": dia(d), "valor": D(100), "historico": ""}
        self.assertEqual(len(conciliar([x("03/12/2026"), x("05/12/2026")], [x("01/12/2026"), x("03/12/2026")])[0]), 2)

if __name__ == "__main__": unittest.main()
