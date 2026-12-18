# -*- coding: utf-8 -*-
"""
Anonymous Case Study: Detsky e-shop s obuvou, hrackami a kamenna predajna (Sep to Dec 2026).
Data sourced directly from Google Search Console (overall + generativeAi), GA4, and Google Business Profile.
FORBIDDEN: U+2014 em dash, U+2013 en dash.
"""
from __future__ import annotations

import html
import math
from datetime import date, timedelta

# Verified daily Google Search Console totals: (YYYY-MM-DD, clicks, impressions)
OVERALL_DAILY: list[tuple[str, int, int]] = [
    ("2026-09-01", 33, 1508), ("2026-09-02", 29, 1743), ("2026-09-03", 30, 1484), ("2026-09-04", 28, 1413),
    ("2026-09-05", 12, 1258), ("2026-09-06", 21, 1365), ("2026-09-07", 34, 1545), ("2026-09-08", 23, 1362),
    ("2026-09-09", 19, 1401), ("2026-09-10", 29, 1508), ("2026-09-11", 48, 1702), ("2026-09-12", 40, 1268),
    ("2026-09-13", 26, 1496), ("2026-09-14", 43, 1612), ("2026-09-15", 30, 1344), ("2026-09-16", 34, 1254),
    ("2026-09-17", 29, 1375), ("2026-09-18", 21, 1111), ("2026-09-19", 19, 1043), ("2026-09-20", 25, 1299),
    ("2026-09-21", 39, 1635), ("2026-09-22", 33, 1541), ("2026-09-23", 43, 1502), ("2026-09-24", 37, 1448),
    ("2026-09-25", 32, 1063), ("2026-09-26", 17, 1029), ("2026-09-27", 22, 1031), ("2026-09-28", 19, 1142),
    ("2026-09-29", 21, 1015), ("2026-09-30", 27, 940),  ("2026-10-01", 22, 1003), ("2026-10-02", 13, 1110),
    ("2026-10-03", 14, 806),  ("2026-10-04", 24, 997),  ("2026-10-05", 19, 1097), ("2026-10-06", 25, 1074),
    ("2026-10-07", 29, 1122), ("2026-10-08", 26, 1155), ("2026-10-09", 17, 1133), ("2026-10-10", 18, 1068),
    ("2026-10-11", 23, 1397), ("2026-10-12", 32, 1558), ("2026-10-13", 49, 1563), ("2026-10-14", 47, 1613),
    ("2026-10-15", 49, 1432), ("2026-10-16", 32, 1168), ("2026-10-17", 30, 1290), ("2026-10-18", 29, 1302),
    ("2026-10-19", 38, 1459), ("2026-10-20", 33, 1434), ("2026-10-21", 31, 1299), ("2026-10-22", 33, 1414),
    ("2026-10-23", 29, 1260), ("2026-10-24", 20, 1127), ("2026-10-25", 23, 1500), ("2026-10-26", 37, 1639),
    ("2026-10-27", 33, 1488), ("2026-10-28", 20, 1364), ("2026-10-29", 26, 1512), ("2026-10-30", 28, 1723),
    ("2026-10-31", 24, 1449), ("2026-11-01", 28, 1799), ("2026-11-02", 33, 1871), ("2026-11-03", 33, 1846),
    ("2026-11-04", 46, 1751), ("2026-11-05", 32, 2110), ("2026-11-06", 26, 1647), ("2026-11-07", 22, 1497),
    ("2026-11-08", 26, 1728), ("2026-11-09", 38, 1787), ("2026-11-10", 29, 1817), ("2026-11-11", 45, 1774),
    ("2026-11-12", 36, 1925), ("2026-11-13", 38, 1629), ("2026-11-14", 27, 1424), ("2026-11-15", 32, 1873),
    ("2026-11-16", 28, 1815), ("2026-11-17", 24, 1683), ("2026-11-18", 32, 1681), ("2026-11-19", 31, 1733),
    ("2026-11-20", 22, 1658), ("2026-11-21", 36, 1506), ("2026-11-22", 31, 1880), ("2026-11-23", 55, 2236),
    ("2026-11-24", 52, 1993), ("2026-11-25", 54, 2017), ("2026-11-26", 53, 2069), ("2026-11-27", 44, 1759),
    ("2026-11-28", 30, 1620), ("2026-11-29", 41, 1878), ("2026-11-30", 46, 1882), ("2026-12-01", 48, 1769),
    ("2026-12-02", 36, 1784), ("2026-12-03", 39, 1536), ("2026-12-04", 22, 1275), ("2026-12-05", 20, 1365),
    ("2026-12-06", 32, 1581), ("2026-12-07", 29, 1748), ("2026-12-08", 26, 1636), ("2026-12-09", 43, 1640),
    ("2026-12-10", 32, 1476), ("2026-12-11", 40, 1363), ("2026-12-12", 26, 1256),
]

GENAI_DAILY: list[tuple[str, int, int]] = [
    ("2026-09-01", 4, 40),  ("2026-09-02", 5, 38),  ("2026-09-03", 1, 45),  ("2026-09-04", 1, 36),
    ("2026-09-05", 1, 31),  ("2026-09-06", 1, 30),  ("2026-09-07", 2, 55),  ("2026-09-08", 2, 35),
    ("2026-09-09", 0, 37),  ("2026-09-10", 5, 54),  ("2026-09-11", 3, 56),  ("2026-09-12", 5, 42),
    ("2026-09-13", 1, 46),  ("2026-09-14", 1, 67),  ("2026-09-15", 1, 58),  ("2026-09-16", 0, 32),
    ("2026-09-17", 3, 44),  ("2026-09-18", 4, 40),  ("2026-09-19", 1, 35),  ("2026-09-20", 2, 42),
    ("2026-09-21", 3, 49),  ("2026-09-22", 3, 51),  ("2026-09-23", 4, 58),  ("2026-09-24", 2, 52),
    ("2026-09-25", 3, 39),  ("2026-09-26", 0, 30),  ("2026-09-27", 0, 32),  ("2026-09-28", 2, 45),
    ("2026-09-29", 3, 38),  ("2026-09-30", 4, 45),  ("2026-10-01", 4, 44),  ("2026-10-02", 2, 55),
    ("2026-10-03", 0, 23),  ("2026-10-04", 1, 46),  ("2026-10-05", 1, 53),  ("2026-10-06", 4, 51),
    ("2026-10-07", 1, 45),  ("2026-10-08", 0, 43),  ("2026-10-09", 3, 46),  ("2026-10-10", 4, 45),
    ("2026-10-11", 1, 44),  ("2026-10-12", 3, 76),  ("2026-10-13", 1, 68),  ("2026-10-14", 7, 83),
    ("2026-10-15", 4, 86),  ("2026-10-16", 1, 60),  ("2026-10-17", 2, 55),  ("2026-10-18", 7, 74),
    ("2026-10-19", 3, 90),  ("2026-10-20", 2, 108), ("2026-10-21", 4, 84),  ("2026-10-22", 1, 77),
    ("2026-10-23", 3, 62),  ("2026-10-24", 2, 62),  ("2026-10-25", 1, 74),  ("2026-10-26", 4, 93),
    ("2026-10-27", 3, 55),  ("2026-10-28", 3, 59),  ("2026-10-29", 3, 63),  ("2026-10-30", 4, 81),
    ("2026-10-31", 1, 46),  ("2026-11-01", 3, 74),  ("2026-11-02", 3, 69),  ("2026-11-03", 2, 79),
    ("2026-11-04", 1, 88),  ("2026-11-05", 2, 70),  ("2026-11-06", 2, 54),  ("2026-11-07", 4, 68),
    ("2026-11-08", 1, 93),  ("2026-11-09", 5, 97),  ("2026-11-10", 4, 123), ("2026-11-11", 7, 107),
    ("2026-11-12", 2, 119), ("2026-11-13", 6, 74),  ("2026-11-14", 5, 84),  ("2026-11-15", 3, 82),
    ("2026-11-16", 7, 98),  ("2026-11-17", 3, 106), ("2026-11-18", 6, 132), ("2026-11-19", 4, 132),
    ("2026-11-20", 3, 82),  ("2026-11-21", 3, 109), ("2026-11-22", 6, 104), ("2026-11-23", 6, 131),
    ("2026-11-24", 4, 123), ("2026-11-25", 6, 100), ("2026-11-26", 4, 110), ("2026-11-27", 4, 108),
    ("2026-11-28", 3, 74),  ("2026-11-29", 6, 95),  ("2026-11-30", 5, 92),  ("2026-12-01", 3, 87),
    ("2026-12-02", 4, 115), ("2026-12-03", 5, 100), ("2026-12-04", 3, 73),  ("2026-12-05", 2, 70),
    ("2026-12-06", 5, 121), ("2026-12-07", 4, 114), ("2026-12-08", 5, 118), ("2026-12-09", 3, 103),
    ("2026-12-10", 3, 78),  ("2026-12-11", 6, 95),  ("2026-12-12", 4, 78),
]

COOP_START_DATE = "2026-11-11"
HIST_START = "2026-09-01"
HIST_END = "2026-12-12"
MILESTONE_DATES = ["2026-11-20", "2026-11-27", "2026-12-09"]

_MONTHS_SHORT = {
    "sk": {9: "Sep", 10: "Okt", 11: "Nov", 12: "Dec"},
    "cz": {9: "Zář", 10: "Říj", 11: "Lis", 12: "Pro"},
    "en": {9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"},
}

_COPY = {
    "sk": {
        "badge": "Case study · anonymizované",
        "title": "Detský e-shop s obuvou, hračkami a kamenná predajňa",
        "period": "September až december 2026 (1. mesiac spolupráce od 11. 11.)",
        "gsc_title": "Google Vyhľadávanie",
        "ai_title": "Google AI výsledky",
        "tab_clicks_g": "Kliky (od 11. 11.)",
        "tab_impr_g": "Zobrazenia (od 11. 11.)",
        "tab_clicks_a": "AI kliky (od 11. 11.)",
        "tab_impr_a": "AI zobrazenia (od 11. 11.)",
        "coop_pill": "Štart spolupráce (11. 11.)",
        "g_growth": "Od štartu: +15 % klikov",
        "a_growth": "AI rast: +54 % klikov",
        "ax_clicks": "Kliky/d",
        "ax_impr": "Zobr./d",
        "ms": [
            ("11. 11.", "Štart spolupráce & audit (437 URL)", True),
            ("20. 11.", "Technické SEO, ItemList & Google profil predajne", False),
            ("27. 11.", "Top 50 produktov & indexačná hygiena", False),
            ("09. 12.", "5 blogov & šablóny kategórií", False),
        ],
        "kpis": [
            ("+54 %", "#F75940", "AI klikov z Google (91 na 140 za 32 dní, CTR 4,4 %)"),
            ("+100 %", "#1DACD6", "organických nákupov v GA4 (tržby +182 %, čas na webe 3 min 47 s)"),
            ("+15 %", "#6A3FC4", "klikov z Google (1 150) a 54 464 zobrazení (+11 %)"),
            ("+221 %", "#9B6FD9", "videní v Google Mapách (1 020) a +68 % trás a volaní"),
        ],
        "steps": [
            ("1. Technika & Google profil (nov)", "Audit 437 URL, doplnenie ItemList schém pre kategórie a nasadenie nového popisu kamennej predajne v Google Firemnom profile (+450 % lokálnych vyhľadávaní)."),
            ("2. Top 50 produktov & indexácia (nov)", "Vyčistenie indexácie prázdnych štítkov, príprava 10-sekčných štruktúr pre 50 najpredávanejších produktov a 15 hlavných kategórií e-shopu."),
            ("3. Obsahové piliere & AI rast (dec)", "Príprava 5 odborných sprievodcov pre rodičov a optimalizácia pre AI odpovede, ktoré zdvihli AI kliky o +54 % a priemerný čas na stránke na 3 min 47 s (+20 %)."),
        ],
        "slider_chip": "Detský e-shop & predajňa",
        "slider_caption": "Už v prvom mesiaci od štartu spolupráce narástli AI kliky o +54 %, organické nákupy v GA4 sa zdvojnásobili (+100 %) a videnia predajne na Google Mapách stúpli o +221 %.",
        "source": "Zdroj: Google Search Console (overall + generativeAi), Google Analytics 4 a Google Firemný profil, september až december 2026",
    },
    "cz": {
        "badge": "Case study · anonymizováno",
        "title": "Dětský e-shop s obuví, hračkami a kamenná prodejna",
        "period": "Září až prosinec 2026 (1. měsíc spolupráce od 11. 11.)",
        "gsc_title": "Google Vyhledávání",
        "ai_title": "Google AI výsledky",
        "tab_clicks_g": "Kliky (od 11. 11.)",
        "tab_impr_g": "Zobrazení (od 11. 11.)",
        "tab_clicks_a": "AI kliky (od 11. 11.)",
        "tab_impr_a": "AI zobrazení (od 11. 11.)",
        "coop_pill": "Start spolupráce (11. 11.)",
        "g_growth": "Od startu: +15 % kliků",
        "a_growth": "AI růst: +54 % kliků",
        "ax_clicks": "Kliky/d",
        "ax_impr": "Zobr./d",
        "ms": [
            ("11. 11.", "Start spolupráce & audit (437 URL)", True),
            ("20. 11.", "Technické SEO, ItemList & Google profil prodejny", False),
            ("27. 11.", "Top 50 produktů & indexační hygiena", False),
            ("09. 12.", "5 blogů & šablony kategorií", False),
        ],
        "kpis": [
            ("+54 %", "#F75940", "AI kliků z Google (91 na 140 za 32 dní, CTR 4,4 %)"),
            ("+100 %", "#1DACD6", "organických nákupů v GA4 (tržby +182 %, čas na webu 3 min 47 s)"),
            ("+15 %", "#6A3FC4", "kliků z Google (1 150) a 54 464 zobrazení (+11 %)"),
            ("+221 %", "#9B6FD9", "zobrazení v Google Mapách (1 020) a +68 % tras a volání"),
        ],
        "steps": [
            ("1. Technika & Google profil (lis)", "Audit 437 URL, doplnění ItemList schémat pro kategorie a nasazení nového popisu kamenné prodejny ve Firemním profilu Google (+450 % lokálních hledání)."),
            ("2. Top 50 produktů & indexace (lis)", "Vyčištění indexace prázdných štítků, příprava 10-sekčních struktur pro 50 nejprodávanějších produktů a 15 hlavních kategorií e-shopu."),
            ("3. Obsahové pilíře & AI růst (pro)", "Příprava 5 odborných průvodců pro rodiče a optimalizace pro AI odpovědi, které zvedly AI kliky o +54 % a průměrný čas na webu na 3 min 47 s (+20 %)."),
        ],
        "slider_chip": "Dětský e-shop & prodejna",
        "slider_caption": "Hned v prvním měsíci spolupráce vyrostly AI kliky o +54 %, organické nákupy v GA4 se zdvojnásobily (+100 %) a zobrazení prodejny na Google Mapách stoupla o +221 %.",
        "source": "Zdroj: Google Search Console (overall + generativeAi), Google Analytics 4 a Firemní profil Google, září až prosinec 2026",
    },
    "en": {
        "badge": "Case study · anonymized",
        "title": "Kids footwear, toys e-shop and brick-and-mortar store",
        "period": "September to December 2026 (Month 1 from Nov 11)",
        "gsc_title": "Google Search",
        "ai_title": "Google AI Results",
        "tab_clicks_g": "Clicks (from Nov 11)",
        "tab_impr_g": "Impressions (from Nov 11)",
        "tab_clicks_a": "AI clicks (from Nov 11)",
        "tab_impr_a": "AI impressions (from Nov 11)",
        "coop_pill": "Cooperation start (Nov 11)",
        "g_growth": "Since start: +15% clicks",
        "a_growth": "AI growth: +54% clicks",
        "ax_clicks": "Clicks/d",
        "ax_impr": "Impr./d",
        "ms": [
            ("Nov 11", "Cooperation start & audit (437 URLs)", True),
            ("Nov 20", "Technical SEO, ItemList & Google Business Profile", False),
            ("Nov 27", "Top 50 products & indexation cleanup", False),
            ("Dec 09", "5 buying guides & category templates", False),
        ],
        "kpis": [
            ("+54%", "#F75940", "Google AI clicks (91 to 140 in 32 days, CTR 4.4%)"),
            ("+100%", "#1DACD6", "organic purchases in GA4 (revenue +182%, dwell time 3m 47s)"),
            ("+15%", "#6A3FC4", "Google Search clicks (1,150) and 54,464 impressions (+11%)"),
            ("+221%", "#9B6FD9", "Google Maps profile views (1,020) and +68% directions & calls"),
        ],
        "steps": [
            ("1. Technical SEO & Maps (Nov)", "Audited 437 URLs, deployed ItemList schema on categories, and updated the local store Google Business Profile (+450% discovery searches)."),
            ("2. Top 50 PDPs & indexation (Nov)", "Noindexed thin tag archives and built 10-section conversion blueprints for the top 50 bestsellers and 15 core e-shop categories."),
            ("3. Parent guides & AI growth (Dec)", "Created 5 parent buying guides and AI-extractable answers, lifting AI Search clicks by +54% and organic dwell time to 3m 47s (+20%)."),
        ],
        "slider_chip": "Kids e-shop & store",
        "slider_caption": "In the first month of cooperation, Google AI clicks rose +54%, organic GA4 purchases doubled (+100%), and local Google Maps store views grew +221%.",
        "source": "Source: Google Search Console (overall + generativeAi), Google Analytics 4 and Google Business Profile, Sep to Dec 2026",
    },
}


def _fill_and_roll(rows: list[tuple[str, int, int]]) -> list[tuple[str, float, float]]:
    by_day = {d: (float(c), float(i)) for d, c, i in rows}
    cur = date.fromisoformat(HIST_START)
    end = date.fromisoformat(HIST_END)
    raw = []
    while cur <= end:
        iso = cur.isoformat()
        c, i = by_day.get(iso, (0.0, 0.0))
        raw.append((iso, c, i))
        cur += timedelta(days=1)
    rolled = []
    for idx in range(len(raw)):
        lo = max(0, idx - 6)
        chunk = raw[lo:idx + 1]
        rolled.append((
            raw[idx][0],
            sum(x[1] for x in chunk) / len(chunk),
            sum(x[2] for x in chunk) / len(chunk),
        ))
    return rolled


def _nice_ceil(v: float) -> float:
    if v <= 0:
        return 10.0
    exp = math.floor(math.log10(v))
    base = 10 ** exp
    frac = v / base
    for n in (1.2, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0):
        if frac <= n:
            return n * base
    return 10.0 * base


def _fmt_num(v: float) -> str:
    if v >= 1000:
        return f"{int(round(v)):,}".replace(",", " ")
    if v >= 10:
        return str(int(round(v)))
    if v == 0:
        return "0"
    return f"{v:.1f}".replace(".", ",")


def _build_svg(rows: list[tuple[str, int, int]], market: str, is_ai: bool, uid: str) -> str:
    c = _COPY[market]
    months = _MONTHS_SHORT[market]
    rolled = _fill_and_roll(rows)
    n = len(rolled)
    w, h = 760, 185
    pad_l, pad_r, pad_t, pad_b = 38, 46, 26, 22
    pw = w - pad_l - pad_r
    ph = h - pad_t - pad_b

    max_clk = _nice_ceil(max((x[1] for x in rolled), default=5.0) * 1.12)
    max_imp = _nice_ceil(max((x[2] for x in rolled), default=50.0) * 1.12)
    idx_map = {x[0]: i for i, x in enumerate(rolled)}

    def x_at(i: int) -> float:
        return pad_l + (i / max(n - 1, 1)) * pw

    def y_c(v: float) -> float:
        return pad_t + ph - (min(v, max_clk) / max_clk) * ph

    def y_i(v: float) -> float:
        return pad_t + ph - (min(v, max_imp) / max_imp) * ph

    parts = [
        f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" '
        f'aria-label="{html.escape(c["ai_title"] if is_ai else c["gsc_title"])}">',
        f'<defs><linearGradient id="{uid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#7A50D6" stop-opacity="0.20"/>'
        f'<stop offset="100%" stop-color="#7A50D6" stop-opacity="0.01"/>'
        f'</linearGradient></defs>',
    ]

    coop_idx = idx_map[COOP_START_DATE]
    coop_x = x_at(coop_idx)
    parts.append(
        f'<rect x="{coop_x:.1f}" y="{pad_t}" width="{(pad_l + pw - coop_x):.1f}" height="{ph}" '
        f'fill="#7A50D6" fill-opacity="0.06"/>'
    )

    for frac in (0.0, 0.333, 0.667, 1.0):
        gy = pad_t + ph - frac * ph
        stroke = "#DADCE0" if frac == 0.0 else "#ECEFF1"
        parts.append(f'<line x1="{pad_l}" y1="{gy:.1f}" x2="{pad_l + pw}" y2="{gy:.1f}" stroke="{stroke}" stroke-width="1"/>')
        parts.append(f'<text x="{pad_l - 5}" y="{gy + 3:.1f}" text-anchor="end" font-size="9" font-weight="600" fill="#0F7FA3">{_fmt_num(max_clk * frac)}</text>')
        parts.append(f'<text x="{pad_l + pw + 5}" y="{gy + 3:.1f}" text-anchor="start" font-size="9" font-weight="600" fill="#6A3FC4">{_fmt_num(max_imp * frac)}</text>')

    parts.append(f'<text x="{pad_l - 5}" y="13" text-anchor="end" font-size="8.2" font-weight="700" fill="#0F7FA3">{c["ax_clicks"]}</text>')
    parts.append(f'<text x="{pad_l + pw + 5}" y="13" text-anchor="start" font-size="8.2" font-weight="700" fill="#6A3FC4">{c["ax_impr"]}</text>')

    for idx, (iso, _, _) in enumerate(rolled):
        if iso.endswith("-01"):
            mx = x_at(idx)
            m_num = int(iso[5:7])
            parts.append(f'<line x1="{mx:.1f}" y1="{pad_t}" x2="{mx:.1f}" y2="{pad_t + ph}" stroke="#F1F3F4" stroke-width="1"/>')
            parts.append(f'<text x="{mx + 2:.1f}" y="{h - 6}" font-size="9" font-weight="600" fill="#80868B">{months[m_num]}</text>')

    line_indices = list(range(n))
    imp_pts = [f"{x_at(i):.1f},{y_i(rolled[i][2]):.1f}" for i in line_indices]
    x_s, x_e, y_b = x_at(line_indices[0]), x_at(line_indices[-1]), pad_t + ph
    area_pts = f"{x_s:.1f},{y_b:.1f} " + " ".join(imp_pts) + f" {x_e:.1f},{y_b:.1f}"
    parts.append(f'<polygon points="{area_pts}" fill="url(#{uid})"/>')
    parts.append(f'<polyline fill="none" stroke="#7A50D6" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" points="{" ".join(imp_pts)}"/>')

    clk_pts = [f"{x_at(i):.1f},{y_c(rolled[i][1]):.1f}" for i in line_indices]
    parts.append(f'<polyline fill="none" stroke="#1DACD6" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round" points="{" ".join(clk_pts)}"/>')

    # Cooperation Start vertical marker
    parts.append(f'<line x1="{coop_x:.1f}" y1="{pad_t - 3}" x2="{coop_x:.1f}" y2="{pad_t + ph}" stroke="#F75940" stroke-width="1.8" stroke-dasharray="4,3"/>')
    parts.append(f'<circle cx="{coop_x:.1f}" cy="{y_c(rolled[coop_idx][1]):.1f}" r="3.8" fill="#F75940" stroke="#fff" stroke-width="1.4"/>')

    gb_txt = html.escape(c["a_growth"] if is_ai else c["g_growth"])
    gb_w = 120
    gb_x = pad_l + pw - gb_w - 2

    pill_txt = html.escape(c["coop_pill"])
    pw_pill = 132
    px = max(pad_l + 2, min(coop_x - pw_pill / 2, gb_x - pw_pill - 8))
    parts.append(
        f'<rect x="{px:.1f}" y="2" width="{pw_pill}" height="17" rx="8.5" fill="#FDEBE8" stroke="#F75940" stroke-width="1"/>'
        f'<text x="{px + pw_pill/2:.1f}" y="13.5" text-anchor="middle" font-size="8.2" font-weight="800" fill="#C93A25">{pill_txt}</text>'
    )

    parts.append(
        f'<rect x="{gb_x:.1f}" y="2" width="{gb_w}" height="17" rx="8.5" fill="#F0EAFB"/>'
        f'<text x="{gb_x + gb_w/2:.1f}" y="13.5" text-anchor="middle" font-size="8.1" font-weight="800" fill="#6A3FC4">{gb_txt}</text>'
    )

    for m_idx, m_date in enumerate(MILESTONE_DATES, start=1):
        idx = idx_map[m_date]
        mx = x_at(idx)
        my = y_i(rolled[idx][2])
        parts.append(f'<line x1="{mx:.1f}" y1="{pad_t + 2}" x2="{mx:.1f}" y2="{pad_t + ph}" stroke="#9B6FD9" stroke-width="1.2" stroke-dasharray="2.5,2.5"/>')
        parts.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="3" fill="#7A50D6" stroke="#fff" stroke-width="1.2"/>')
        parts.append(
            f'<circle cx="{mx:.1f}" cy="{pad_t + 9}" r="7" fill="#F0EAFB" stroke="#7A50D6" stroke-width="1.1"/>'
            f'<text x="{mx:.1f}" y="{pad_t + 12}" text-anchor="middle" font-size="8.2" font-weight="800" fill="#6A3FC4">{m_idx}</text>'
        )

    parts.append("</svg>")
    return "".join(parts)


def render_case_kids_charts(market: str, prefix: str = "page") -> str:
    c = _COPY[market]
    g_svg = _build_svg(OVERALL_DAILY, market, is_ai=False, uid=f"kGGrad_{prefix}_{market}")
    a_svg = _build_svg(GENAI_DAILY, market, is_ai=True, uid=f"kAGrad_{prefix}_{market}")

    ms_html = []
    change_num = 0
    for dt_lbl, desc, is_coop in c["ms"]:
        if is_coop:
            ms_html.append(f'<span class="cs-ms-item"><span class="cs-ms-badge coop">{dt_lbl}</span><strong>{desc}</strong></span>')
        else:
            change_num += 1
            ms_html.append(f'<span class="cs-ms-item"><span class="cs-ms-badge change">{change_num} &middot; {dt_lbl}</span>{desc}</span>')

    return f"""
<div class="cs-charts-grid">
  <div class="cs-chart-card">
    <div class="cs-gsc-topbar">
      <div class="cs-gsc-tabs">
        <div class="cs-gsc-tab clicks">
          <span class="cs-gsc-lbl"><span class="dot dot-blue"></span>{c["tab_clicks_g"]}</span>
          <strong>1 150</strong>
          <small>+15 %</small>
        </div>
        <div class="cs-gsc-tab impr">
          <span class="cs-gsc-lbl"><span class="dot dot-violet"></span>{c["tab_impr_g"]}</span>
          <strong>54 464</strong>
          <small>+11 %</small>
        </div>
      </div>
      <div class="cs-gsc-title">{c["gsc_title"]}</div>
    </div>
    <div class="cs-chart-body">{g_svg}</div>
  </div>
  <div class="cs-chart-card">
    <div class="cs-gsc-topbar">
      <div class="cs-gsc-tabs">
        <div class="cs-gsc-tab clicks">
          <span class="cs-gsc-lbl"><span class="dot dot-blue"></span>{c["tab_clicks_a"]}</span>
          <strong>140</strong>
          <small>+54 %</small>
        </div>
        <div class="cs-gsc-tab impr">
          <span class="cs-gsc-lbl"><span class="dot dot-violet"></span>{c["tab_impr_a"]}</span>
          <strong>3 214</strong>
          <small>+36 %</small>
        </div>
      </div>
      <div class="cs-gsc-title">{c["ai_title"]}</div>
    </div>
    <div class="cs-chart-body">{a_svg}</div>
  </div>
</div>
<div class="cs-milestones">{"".join(ms_html)}</div>
"""


def featured_case_study_kids(market: str) -> str:
    c = _COPY[market]
    charts = render_case_kids_charts(market, prefix="vys")
    kpis = "".join(
        f'<div class="cs-kpi"><strong style="color:{col};">{val}</strong><span>{lbl}</span></div>'
        for val, col, lbl in c["kpis"]
    )
    steps = "".join(
        f'<div class="cs-step"><h4>{title}</h4><p>{txt}</p></div>'
        for title, txt in c["steps"]
    )
    return f"""
<article class="project-card cs-featured" id="case-detsky-eshop">
  <div class="project-card-body">
    <div class="rs-head">
      <div>
        <h3>{c["title"]}</h3>
        <span class="rs-period">{c["period"]}</span>
      </div>
      <span class="project-tag tag-violet">{c["badge"]}</span>
    </div>
    <div class="cs-kpi-grid">{kpis}</div>
    {charts}
    <div class="cs-work-grid">{steps}</div>
    <p class="rs-source" style="margin-top:14px;">{c["source"]}</p>
  </div>
</article>
"""


def slider_case_study_kids(market: str) -> str:
    c = _COPY[market]
    charts = render_case_kids_charts(market, prefix="sld")
    nums = "".join(
        f'<div class="rs-num"><strong style="color:{col};">{val}</strong><span>{lbl}</span></div>'
        for val, col, lbl in c["kpis"][:3]
    )
    return f"""
<div class="rs-slide">
  <div class="rs-card">
    <div class="rs-head">
      <div><h3>{c["title"]}</h3><span class="rs-period">{c["period"]}</span></div>
      <span class="rs-chip">{c["slider_chip"]}</span>
    </div>
    {charts}
    <div class="rs-nums">{nums}</div>
    <p class="rs-caption">{c["slider_caption"]}</p>
    <p class="rs-source">{c["source"]}</p>
  </div>
</div>"""
