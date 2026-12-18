import json, math, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from cluster_atlas.core import (analyze, best_month, chart_svg, demo_clusters,
                                enrich, linear_diameter_ly, max_altitude_deg,
                                rank, stellar_density, visibility_score)
from cluster_atlas.server import make_server
from cluster_atlas.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


def i18n_dicts():
    start = PAGE.index("const I18N=") + len("const I18N=")
    depth = 0
    for i in range(start, len(PAGE)):
        if PAGE[i] == "{":
            depth += 1
        elif PAGE[i] == "}":
            depth -= 1
            if depth == 0:
                return json.loads(PAGE[start:i + 1])
    raise AssertionError("I18N not found")


class TestCore(unittest.TestCase):
    def test_demo_summary(self):
        s = analyze(demo_clusters())
        self.assertEqual(s["count"], 12)
        self.assertEqual(s["nearest"], "Hyades")
        self.assertEqual(s["oldest"], "M67")
        self.assertEqual(s["widest"], "Double Cluster")
        self.assertEqual(s["best"], "Ptolemy Cluster (M7)")
        scores = [c["visibility"] for c in s["clusters"]]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_linear_diameter(self):
        # Pleiades: 444 ly, 110 arcmin -> about 14.2 ly across
        self.assertAlmostEqual(linear_diameter_ly(444, 110), 14.21, places=1)
        self.assertAlmostEqual(linear_diameter_ly(1000, 60),
                               2 * 1000 * math.tan(math.radians(0.5)), places=2)

    def test_density(self):
        d = stellar_density(1000, 14.21)
        expected = 1000 / (4 / 3 * math.pi * (14.21 / 2) ** 3) * 1000
        self.assertAlmostEqual(d, expected, places=2)
        self.assertEqual(stellar_density(10, 0), 0.0)
        # denser when the same stars fit in a smaller sphere
        self.assertGreater(stellar_density(100, 5), stellar_density(100, 20))

    def test_best_month(self):
        self.assertEqual(best_month(17.90), 7)    # M7 -> July
        self.assertEqual(best_month(12.89), 4)    # Jewel Box -> April
        self.assertIn(best_month(3.78), (11, 12))  # Pleiades -> Nov/Dec
        for ra in [i / 2 for i in range(48)]:
            self.assertIn(best_month(ra), range(1, 13))

    def test_visibility_and_altitude(self):
        jewel = [c for c in demo_clusters() if "Jewel" in c["name"]][0]
        self.assertAlmostEqual(max_altitude_deg(-60.37, -60.37), 90.0)
        self.assertEqual(visibility_score(jewel, 50.0), 0.0)  # never rises
        self.assertGreater(visibility_score(jewel, -23.5),
                           visibility_score(jewel, 10.0))
        pleiades = demo_clusters()[0]
        self.assertTrue(0 < visibility_score(pleiades, 24.12) <= 100)

    def test_filter_and_rank(self):
        rows = rank(demo_clusters(), latitude=-23.5, min_stars=1000)
        self.assertEqual({c["name"] for c in rows},
                         {"Pleiades (M45)", "Praesepe (M44)", "Wild Duck (M11)"})
        bright = rank(demo_clusters(), max_magnitude=2.0)
        self.assertTrue(all(c["magnitude"] <= 2.0 for c in bright))
        self.assertGreaterEqual(len(bright), 3)
        with self.assertRaises(ValueError):
            analyze(demo_clusters(), min_stars=99999)

    def test_enrich_and_errors(self):
        c = enrich(demo_clusters()[0], latitude=-23.5)
        for key in ("diameter_ly", "density_per_1000_ly3", "best_month",
                    "max_altitude_deg", "visibility"):
            self.assertIn(key, c)
        with self.assertRaises(ValueError):
            analyze([])
        with self.assertRaises(ValueError):
            analyze([dict(demo_clusters()[0], ra_h=25)])
        with self.assertRaises(ValueError):
            analyze([dict(demo_clusters()[0], distance_ly=0)])
        with self.assertRaises(ValueError):
            analyze(demo_clusters(), latitude=999)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_clusters()), chart_svg(demo_clusters()))
        self.assertIn("Jewel Box (NGC 4755)", chart_svg(demo_clusters()))
        self.assertIn("#93c5fd", chart_svg(demo_clusters()))

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/clusters.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh)["clusters"])["count"], 12)


class TestServerAndI18n(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server(0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode()

    def test_health_demo_page(self):
        status, body = self.get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body),
                         {"ok": True, "agente": "ara1474", "porta": 14740})
        status, body = self.get("/api/demo")
        self.assertEqual(json.loads(body)["count"], 12)
        status, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn("ARA 1474", body)
        self.assertIn("#93c5fd", body)

    def test_post_atlas(self):
        payload = json.dumps({"clusters": demo_clusters(),
                              "latitude": 40.0, "min_stars": 500}).encode()
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/atlas",
                                     data=payload,
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            data = json.loads(r.read())
        self.assertEqual(data["latitude"], 40.0)
        self.assertTrue(all(c["stars"] >= 500 for c in data["clusters"]))

    def test_trilingual_page(self):
        dicts = i18n_dicts()
        self.assertEqual(set(dicts), {"en", "pt", "es"})
        key_sets = {lang: set(d) for lang, d in dicts.items()}
        self.assertEqual(key_sets["en"], key_sets["pt"])
        self.assertEqual(key_sets["en"], key_sets["es"])
        self.assertGreaterEqual(len(key_sets["en"]), 25)
        for needle in ["localStorage", "ara1474-lang", 'data-lang="en"',
                       'data-lang="pt"', 'data-lang="es"',
                       "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "14740"]:
                self.assertIn(link, txt, f)


if __name__ == "__main__":
    unittest.main()
