import argparse, json, sys
from .core import analyze, chart_svg, demo_clusters
from .server import serve

TITLES = {"en": "ARA 1474 — Open Cluster Atlas (demo, 2026-12-18)",
          "pt": "ARA 1474 — Atlas de Aglomerados Abertos (demo, 2026-12-18)",
          "es": "ARA 1474 — Atlas de Cúmulos Abiertos (demo, 2026-12-18)"}
MONTHS = {"en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
          "pt": "jan fev mar abr mai jun jul ago set out nov dez".split(),
          "es": "ene feb mar abr may jun jul ago sep oct nov dic".split()}


def show(summary, lang="en"):
    months = MONTHS.get(lang, MONTHS["en"])
    print(TITLES.get(lang, TITLES["en"]))
    print(f"latitude {summary['latitude']} · ranked by visibility")
    for c in summary["clusters"]:
        print(f"- {c['name']:<26} {c['constellation']:<12} {float(c['distance_ly']):>6.0f} ly  "
              f"age {float(c['age_myr']):>5.0f} Myr  {int(c['stars']):>5} stars  "
              f"⌀ {c['diameter_ly']:>6.1f} ly  best {months[c['best_month'] - 1]}  "
              f"score {c['visibility']:.1f}")
    print(f"{summary['count']} clusters · nearest {summary['nearest']} ({summary['nearest_ly']:.0f} ly) · "
          f"youngest {summary['youngest']} ({summary['youngest_myr']:.0f} Myr) · "
          f"oldest {summary['oldest']} ({summary['oldest_myr']:.0f} Myr) · "
          f"widest {summary['widest']} ({summary['widest_ly']} ly) · best {summary['best']}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1474 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1474")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "atlas", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--lat", type=float, default=-23.5, help="observer latitude")
    ap.add_argument("--min-stars", type=int, default=0)
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_clusters(), a.lat, a.min_stars), a.lang)
        return 0
    if a.cmd == "atlas":
        if not a.arg:
            print("usage: ara1474 atlas exemplo/clusters.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        clusters = data["clusters"] if isinstance(data, dict) else data
        show(analyze(clusters, a.lat, a.min_stars), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_clusters(), a.lat))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
