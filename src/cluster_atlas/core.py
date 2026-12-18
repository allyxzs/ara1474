"""Core of ARA 1474 Open Cluster Atlas.

A local catalogue of real open star clusters with derived quantities:
linear diameter from angular size, approximate stellar density, the
approximate month of opposition (best evening observing) from right
ascension, and a visibility score for a given observer latitude.
Catalogue values are rounded, commonly published approximations.
"""
import math
from xml.sax.saxutils import escape

AGENT = "ara1474"
PORT = 14740
DATE = "2026-12-18"
ACCENT = "#93c5fd"

REQUIRED = ("name", "constellation", "ra_h", "dec_deg", "distance_ly",
            "age_myr", "stars", "angular_arcmin", "magnitude")


def linear_diameter_ly(distance_ly, angular_arcmin):
    """Linear diameter (ly) subtended by an angular diameter at a distance."""
    half = math.radians(float(angular_arcmin) / 60.0) / 2.0
    return round(2.0 * float(distance_ly) * math.tan(half), 2)


def stellar_density(stars, diameter_ly):
    """Approximate stars per 1,000 cubic light-years (spherical volume)."""
    radius = float(diameter_ly) / 2.0
    if radius <= 0:
        return 0.0
    volume = 4.0 / 3.0 * math.pi * radius ** 3
    return round(float(stars) / volume * 1000.0, 3)


def best_month(ra_h):
    """Approximate month (1-12) of opposition, from right ascension in hours.

    At opposition the Sun's right ascension is the object's RA + 12h. The
    Sun's RA is ~0h at the March equinox (about 20 March, month 3.65) and
    grows by about 2h per month.
    """
    sun_ra = (float(ra_h) + 12.0) % 24.0
    month = 3.65 + sun_ra / 2.0
    if month > 12.0:
        month -= 12.0
    return int(round(month)) % 12 or 12


def max_altitude_deg(latitude, dec_deg):
    """Highest altitude above the horizon (deg) at meridian crossing."""
    return round(90.0 - abs(float(latitude) - float(dec_deg)), 2)


def visibility_score(cluster, latitude):
    """0-100 score: culmination altitude (50), brightness (30), size (20)."""
    alt = max_altitude_deg(latitude, cluster["dec_deg"])
    if alt <= 0:
        return 0.0
    alt_part = alt / 90.0 * 50.0
    mag_part = max(0.0, min(1.0, (8.0 - float(cluster["magnitude"])) / 8.0)) * 30.0
    size_part = max(0.0, min(1.0, math.log10(max(1.0, float(cluster["angular_arcmin"]))) / 2.0)) * 20.0
    return round(alt_part + mag_part + size_part, 1)


def validate(clusters):
    if not clusters:
        raise ValueError("no clusters")
    for c in clusters:
        for key in REQUIRED:
            if key not in c or c[key] in (None, ""):
                raise ValueError(f"cluster missing {key}: {c.get('name', '?')}")
        if not 0.0 <= float(c["ra_h"]) < 24.0:
            raise ValueError(f"bad right ascension: {c['name']}")
        if not -90.0 <= float(c["dec_deg"]) <= 90.0:
            raise ValueError(f"bad declination: {c['name']}")
        for key in ("distance_ly", "age_myr", "stars", "angular_arcmin"):
            if float(c[key]) <= 0:
                raise ValueError(f"{key} must be positive: {c['name']}")


def enrich(cluster, latitude=-23.5):
    c = dict(cluster)
    c["diameter_ly"] = linear_diameter_ly(c["distance_ly"], c["angular_arcmin"])
    c["density_per_1000_ly3"] = stellar_density(c["stars"], c["diameter_ly"])
    c["best_month"] = best_month(c["ra_h"])
    c["max_altitude_deg"] = max_altitude_deg(latitude, c["dec_deg"])
    c["visibility"] = visibility_score(c, latitude)
    return c


def analyze(clusters, latitude=-23.5, min_stars=0):
    validate(clusters)
    if not -90.0 <= float(latitude) <= 90.0:
        raise ValueError("latitude out of range")
    rows = [enrich(c, latitude) for c in clusters
            if float(c["stars"]) >= float(min_stars)]
    rows.sort(key=lambda c: (-c["visibility"], float(c["distance_ly"]), c["name"]))
    if not rows:
        raise ValueError("no clusters match the filter")
    nearest = min(rows, key=lambda c: float(c["distance_ly"]))
    youngest = min(rows, key=lambda c: float(c["age_myr"]))
    oldest = max(rows, key=lambda c: float(c["age_myr"]))
    widest = max(rows, key=lambda c: c["diameter_ly"])
    return {
        "agent": AGENT, "date": DATE, "latitude": float(latitude),
        "min_stars": int(min_stars), "count": len(rows),
        "constellations": sorted({c["constellation"] for c in rows}),
        "nearest": nearest["name"], "nearest_ly": float(nearest["distance_ly"]),
        "youngest": youngest["name"], "youngest_myr": float(youngest["age_myr"]),
        "oldest": oldest["name"], "oldest_myr": float(oldest["age_myr"]),
        "widest": widest["name"], "widest_ly": widest["diameter_ly"],
        "best": rows[0]["name"], "best_visibility": rows[0]["visibility"],
        "clusters": rows,
    }


def rank(clusters, latitude=-23.5, min_stars=0, max_magnitude=None):
    """Filtered clusters ranked by visibility from the given latitude."""
    rows = analyze(clusters, latitude, min_stars)["clusters"]
    if max_magnitude is not None:
        rows = [c for c in rows if float(c["magnitude"]) <= float(max_magnitude)]
    return rows


def demo_clusters():
    """Real open clusters; rounded catalogue approximations."""
    return [
        {"name": "Pleiades (M45)", "constellation": "Taurus", "ra_h": 3.78, "dec_deg": 24.12,
         "distance_ly": 444, "age_myr": 100, "stars": 1000, "angular_arcmin": 110, "magnitude": 1.6},
        {"name": "Hyades", "constellation": "Taurus", "ra_h": 4.45, "dec_deg": 15.87,
         "distance_ly": 153, "age_myr": 625, "stars": 300, "angular_arcmin": 330, "magnitude": 0.5},
        {"name": "Praesepe (M44)", "constellation": "Cancer", "ra_h": 8.67, "dec_deg": 19.98,
         "distance_ly": 577, "age_myr": 600, "stars": 1000, "angular_arcmin": 95, "magnitude": 3.7},
        {"name": "Double Cluster", "constellation": "Perseus", "ra_h": 2.32, "dec_deg": 57.13,
         "distance_ly": 7500, "age_myr": 14, "stars": 600, "angular_arcmin": 60, "magnitude": 4.3},
        {"name": "Wild Duck (M11)", "constellation": "Scutum", "ra_h": 18.85, "dec_deg": -6.27,
         "distance_ly": 6200, "age_myr": 220, "stars": 2900, "angular_arcmin": 14, "magnitude": 6.3},
        {"name": "Jewel Box (NGC 4755)", "constellation": "Crux", "ra_h": 12.89, "dec_deg": -60.37,
         "distance_ly": 6400, "age_myr": 14, "stars": 100, "angular_arcmin": 10, "magnitude": 4.2},
        {"name": "M35", "constellation": "Gemini", "ra_h": 6.15, "dec_deg": 24.33,
         "distance_ly": 2800, "age_myr": 150, "stars": 200, "angular_arcmin": 28, "magnitude": 5.1},
        {"name": "Ptolemy Cluster (M7)", "constellation": "Scorpius", "ra_h": 17.90, "dec_deg": -34.79,
         "distance_ly": 980, "age_myr": 200, "stars": 80, "angular_arcmin": 80, "magnitude": 3.3},
        {"name": "Alpha Persei Cluster", "constellation": "Perseus", "ra_h": 3.37, "dec_deg": 49.0,
         "distance_ly": 560, "age_myr": 90, "stars": 100, "angular_arcmin": 185, "magnitude": 1.2},
        {"name": "Butterfly Cluster (M6)", "constellation": "Scorpius", "ra_h": 17.67, "dec_deg": -32.22,
         "distance_ly": 1600, "age_myr": 95, "stars": 80, "angular_arcmin": 25, "magnitude": 4.2},
        {"name": "M67", "constellation": "Cancer", "ra_h": 8.85, "dec_deg": 11.82,
         "distance_ly": 2700, "age_myr": 4000, "stars": 500, "angular_arcmin": 30, "magnitude": 6.1},
        {"name": "Owl Cluster (NGC 457)", "constellation": "Cassiopeia", "ra_h": 1.32, "dec_deg": 58.28,
         "distance_ly": 7900, "age_myr": 21, "stars": 150, "angular_arcmin": 13, "magnitude": 6.4},
    ]


def chart_svg(clusters, latitude=-23.5):
    """Deterministic bar chart of visibility scores, generated by the code."""
    rows = analyze(clusters, latitude)["clusters"]
    width, row_h, top = 920, 34, 96
    height = top + row_h * len(rows) + 46
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
           'role="img" aria-label="Open cluster visibility chart">',
           f'<rect width="{width}" height="{height}" fill="#050b18"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" '
           'fill="#eff6ff">ARA 1474 — Visibility score by cluster</text>',
           f'<text x="40" y="74" font-family="monospace" font-size="14" fill="{ACCENT}">'
           f'observer latitude {float(latitude):.1f}° · altitude + brightness + size, 0–100</text>']
    for i, c in enumerate(rows):
        y = top + i * row_h
        bar = c["visibility"] / 100.0 * 430.0
        out.append(f'<text x="40" y="{y + 19}" font-family="monospace" font-size="14" '
                   f'fill="#dbeafe">{escape(c["name"])}</text>')
        out.append(f'<rect x="330" y="{y}" width="430" height="22" rx="11" fill="#1e293b"/>')
        out.append(f'<rect x="330" y="{y}" width="{bar:.1f}" height="22" rx="11" fill="{ACCENT}"/>')
        out.append(f'<text x="776" y="{y + 17}" font-family="monospace" font-size="14" '
                   f'fill="#eff6ff">{c["visibility"]:.1f}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
