import csv
import importlib.machinery
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parent.parent
ORNEK = REPO / "ornek/kahve-ornegi"
CLI = REPO / "bin/reklam"
yukleyici = importlib.machinery.SourceFileLoader("reklam", str(CLI))
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("reklam", yukleyici))
yukleyici.exec_module(R)


def calistir(*arg, veri):
    return subprocess.run([sys.executable, str(CLI), *map(str, arg)], capture_output=True, text=True,
                          env={**os.environ, "REKLAM_VERI": str(veri)})


class Klasor(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.k = Path(self.t.name)

    def test_yeni_acar_ustune_yazmaz(self):
        self.assertEqual(calistir("yeni", "Işık Çiçekçilik", veri=self.k).returncode, 0)
        kart = self.k / "isik-cicekcilik/musteri.json"
        self.assertEqual(json.loads(kart.read_text(encoding="utf-8"))["ad"], "Işık Çiçekçilik")
        kart.write_text("{}")
        self.assertEqual(calistir("yeni", "IŞIK çiçekçilik", veri=self.k).returncode, 2)
        self.assertEqual(kart.read_text(), "{}")

    def test_bos_kart_ve_sablon_kalir(self):
        calistir("yeni", "Deneme", veri=self.k)
        self.assertIn("eksik", calistir("durum", "Deneme", veri=self.k).stdout)
        p = calistir("plan-kontrol", "Deneme", self.k / "deneme/kampanya/sablon.json", veri=self.k)
        self.assertEqual(p.returncode, 1, p.stderr)

    def test_repo_icine_ve_disina_kacmaz(self):
        self.assertEqual(calistir("yeni", "x", veri=REPO / "veri").returncode, 2)
        self.assertFalse((REPO / "veri").exists())
        calistir("yeni", "../../kacak", veri=self.k)
        self.assertEqual([p.name for p in self.k.iterdir()], ["kacak"])


class Fark(unittest.TestCase):
    def tara(self, tarih, tam, *idler, ulke="TR"):
        return {"tarih": R.gun(tarih, ""), "ulke": ulke, "sayfalar": {"1": {
            "ad": "S", "tam": tam, "rek": {i: {"id": i, "baslangic": "2026-12-01"} for i in idler}}}}

    def test_yeni_suren_kaybolan(self):
        o = R.fark_hesapla(self.tara("2026-12-10", True, "a", "b"), self.tara("2026-12-17", True, "b", "c"))[0][0]
        self.assertEqual((o["yeni"], o["suren"], o["kaybolan"]), (["c"], ["b"], ["a"]))
        self.assertEqual(o["yas"]["b"], 16)
        self.assertTrue(o["yeni_kesin"] and o["kaybolan_kesin"])

    def test_eksik_liste_kesin_degil(self):
        o = R.fark_hesapla(self.tara("2026-12-10", True, "a"), self.tara("2026-12-17", False))[0][0]
        self.assertFalse(o["kaybolan_kesin"])

    def test_farkli_ulke_durur(self):
        with self.assertRaises(R.Hata):
            R.fark_hesapla(self.tara("2026-12-10", True), self.tara("2026-12-17", True, ulke="DE"))


class Metrik(unittest.TestCase):
    def test_sayi_bicimleri(self):
        self.assertEqual(R.ondalik_bul(["1.234,50"]), ",")
        self.assertEqual(R.ondalik_bul(["1,234.50"]), ".")
        self.assertEqual(R.ondalik_bul(["1.234.567"]), ",")
        self.assertIsNone(R.ondalik_bul(["1.234", "500"]))
        self.assertEqual(R.sayi("₺1.234,50", ","), 1234.5)
        self.assertIsNone(R.sayi("", None))
        for hata in (lambda: R.sayi("1.234", None), lambda: R.ondalik_bul(["1,5", "1.5"])):
            self.assertRaises(R.Hata, hata)

    def dosya(self, metin, ad="a.csv"):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        p = Path(t.name) / ad
        p.write_text(metin, encoding="utf-8")
        return p

    def test_ornek_csv(self):
        r = R.satirlari_oku(ORNEK / "analiz/reklamlar.csv", {}, None)
        self.assertAlmostEqual(R.hesapla(r), 3952.75)
        self.assertAlmostEqual(r[0]["ctr"], 611 / 38200 * 100)
        self.assertAlmostEqual(r[0]["maliyet"], 2140.5 / 58)
        self.assertEqual(r[0]["not"], [])
        self.assertIsNone(r[3]["maliyet"])
        self.assertEqual(len(r[3]["not"]), 2)

    def test_ingilizce_tirnakli_ve_toplam_satiri(self):
        p = self.dosya('Ad name,Amount spent (USD),Impressions,Link clicks\n"A, B","1,200.50","10,000",0\n,1200.50,10000,0\n')
        r = R.satirlari_oku(p, {}, None)
        self.assertEqual([x["ad"] for x in r], ["A, B"])
        R.hesapla(r)
        self.assertEqual(r[0]["harcama"], 1200.5)
        self.assertIsNone(r[0]["cpc"])

    def test_json_eksik_sutun_ve_esle(self):
        r = R.satirlari_oku(self.dosya('{"data":[{"ad_name":"x","ad name":"A","spend":"10.5","impressions":1000}]}', "a.json"), {}, None)
        self.assertEqual(r[0]["harcama"], 10.5)
        p = self.dosya("Ad name,Para,Impressions\nA,5,100\n")
        self.assertRaises(R.Hata, R.satirlari_oku, p, {}, None)
        self.assertEqual(R.satirlari_oku(p, {"harcama": "Para"}, None)[0]["harcama"], 5)


class Plan(unittest.TestCase):
    def setUp(self):
        self.kart = R.oku(ORNEK / "musteri.json")
        self.plan = R.oku(ORNEK / "kampanya/ogleden-sonra.json")

    def test_ornek_gecer(self):
        self.assertEqual(R.plan_denetle(self.kart, self.plan)[0], [])

    def test_bozuklar_kalir(self):
        def boz(yol, deger):
            p = deepcopy(self.plan)
            h = p
            for y in yol[:-1]:
                h = h[y]
            h[yol[-1]] = deger
            return R.plan_denetle(self.kart, p)[0]
        for yol, deger in [(["durum"], "ACTIVE"), (["hedef"], "SALES"), (["optimizasyon"], "VALUE"),
                           (["optimizasyon"], "LANDING_PAGE_VIEWS"), (["butce", "gunluk"], 900),
                           (["butce", "gunluk"], "300"), (["butce", "gunluk"], -5), (["butce", "para_birimi"], "USD"),
                           (["kreatifler", 1, "aci"], "Sessiz masa"), (["kreatifler", 0, "ilk_kare"], ""),
                           (["kreatifler", 0, "kanit"], None), (["kreatifler", 0, "kanca"], "a " * 11),
                           (["kreatifler", 0, "metin"], "Şehrin EN İYİ kahvesi"),
                           (["kreatifler"], self.plan["kreatifler"][:2]), (["ozel_kategori"], None),
                           (["test", "degisken"], ["a", "b"]), (["test", "durdurma_olcutu"], "")]:
            with self.subTest(yol=yol, deger=deger):
                self.assertTrue(boz(yol, deger))


class Ornek(unittest.TestCase):
    def test_butun_komutlar(self):
        for arg, beklenen in [(["durum"], "kahve-ornegi"), (["durum", "kahve-ornegi"], "2 tarama"),
                              (["fark", "kahve-ornegi"], "1?"),
                              (["metrik", ORNEK / "analiz/reklamlar.csv", "--hedef-maliyet", "40"], "3.952,75"),
                              (["plan-kontrol", "kahve-ornegi", ORNEK / "kampanya/ogleden-sonra.json"], "GEÇTİ")]:
            with self.subTest(arg=arg):
                p = calistir(*arg, veri=REPO / "ornek")
                self.assertEqual(p.returncode, 0, p.stderr)
                self.assertIn(beklenen, p.stdout)


if __name__ == "__main__":
    unittest.main()
