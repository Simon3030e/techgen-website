# -*- coding: utf-8 -*-
"""
Case studies with smooth dual-series SVG charts from performance reports:
- ServisProfi (Elektroservis a B2B inziniering)
- EnergyMonitor (E-shop so smart meracimi zariadeniami)
Data sourced from Google Search Console, AI citations tracking, and client performance report (Nov 2026).
FORBIDDEN: U+2014 em dash, U+2013 en dash.
"""
from __future__ import annotations

import html


def _bezier_path(pts: list[tuple[float, float]]) -> str:
    """Build a smooth horizontal-tangent cubic Bezier SVG path from (x, y) points."""
    segs = [f"M {pts[0][0]:.1f},{pts[0][1]:.1f}"]
    for i in range(len(pts) - 1):
        x0, y0 = pts[i]
        x1, y1 = pts[i + 1]
        cx = (x0 + x1) / 2.0
        segs.append(f"C {cx:.1f},{y0:.1f} {cx:.1f},{y1:.1f} {x1:.1f},{y1:.1f}")
    return " ".join(segs)


def _build_smooth_svg(
    *,
    uid: str,
    gsc_vals: list[float],
    ai_vals: list[float],
    week_labels: list[str],
    gsc_legend: str,
    ai_legend: str,
    gsc_pill: str,
    ai_pill: str,
    aria_label: str,
) -> str:
    w, h = 560, 158
    x_start, x_end = 24.0, 444.0
    y_top, y_bot = 30.0, 128.0
    span_y = y_bot - y_top
    n = len(gsc_vals)
    xs = [x_start + (i / max(n - 1, 1)) * (x_end - x_start) for i in range(n)]

    g_pts = [(xs[i], y_bot - gsc_vals[i] * span_y) for i in range(n)]
    a_pts = [(xs[i], y_bot - ai_vals[i] * span_y) for i in range(n)]
    g_d = _bezier_path(g_pts)
    a_d = _bezier_path(a_pts)
    g_area = f"{g_d} L {xs[-1]:.1f},{y_bot:.1f} L {xs[0]:.1f},{y_bot:.1f} Z"
    a_area = f"{a_d} L {xs[-1]:.1f},{y_bot:.1f} L {xs[0]:.1f},{y_bot:.1f} Z"

    grid = "".join(
        f'<line x1="{x_start:.0f}" y1="{gy:.1f}" x2="{x_end + 8:.0f}" y2="{gy:.1f}" '
        f'stroke="{"#DADCE0" if gy == y_bot else "#ECEFF1"}" stroke-width="1" '
        f'{"stroke-dasharray=\"3,3\"" if gy != y_bot else ""}/>'
        for gy in (y_top, (y_top + y_bot) / 2.0, y_bot)
    )

    x_labels = "".join(
        f'<text x="{xs[i]:.1f}" y="146" font-size="9.5" font-weight="600" fill="#80868B" '
        f'text-anchor="middle">{html.escape(week_labels[i])}</text>'
        for i in range(n)
    )

    end_y = g_pts[-1][1]
    pill_x = x_end + 12.0

    return f"""<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(aria_label)}">
  <defs>
    <linearGradient id="gv_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#7A50D6" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#7A50D6" stop-opacity="0.01"/>
    </linearGradient>
    <linearGradient id="ga_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F75940" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#F75940" stop-opacity="0.01"/>
    </linearGradient>
  </defs>
  <circle cx="30" cy="12" r="4" fill="#7A50D6"/>
  <text x="39" y="15.5" font-size="10" font-weight="700" fill="#202124">{html.escape(gsc_legend)}</text>
  <circle cx="236" cy="12" r="4" fill="#F75940"/>
  <text x="245" y="15.5" font-size="10" font-weight="700" fill="#202124">{html.escape(ai_legend)}</text>
  {grid}
  <path d="{g_area}" fill="url(#gv_{uid})"/>
  <path d="{g_d}" fill="none" stroke="#7A50D6" stroke-width="2.5" stroke-linecap="round"/>
  <path d="{a_area}" fill="url(#ga_{uid})"/>
  <path d="{a_d}" fill="none" stroke="#F75940" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="5,3"/>
  <circle cx="{xs[-1]:.1f}" cy="{end_y:.1f}" r="4.5" fill="#7A50D6" stroke="#fff" stroke-width="1.6"/>
  <circle cx="{xs[-1]:.1f}" cy="{a_pts[-1][1]:.1f}" r="4.5" fill="#F75940" stroke="#fff" stroke-width="1.6"/>
  <rect x="{pill_x:.1f}" y="{end_y - 18:.1f}" width="98" height="20" rx="6" fill="#F0EAFB" stroke="#7A50D6" stroke-width="0.9"/>
  <text x="{pill_x + 49:.1f}" y="{end_y - 4.5:.1f}" text-anchor="middle" font-size="9.5" font-weight="800" fill="#6A3FC4">{html.escape(gsc_pill)}</text>
  <rect x="{pill_x:.1f}" y="{end_y + 6:.1f}" width="98" height="20" rx="6" fill="#FDEBE8" stroke="#F75940" stroke-width="0.9"/>
  <text x="{pill_x + 49:.1f}" y="{end_y + 19.5:.1f}" text-anchor="middle" font-size="9.5" font-weight="800" fill="#C93A25">{html.escape(ai_pill)}</text>
  {x_labels}
</svg>"""


_CARDS = {
    "servisprofi": {
        "gsc_vals": [0.629, 0.676, 0.733, 0.808, 0.869],
        "ai_vals": [0.299, 0.397, 0.521, 0.696, 0.869],
        "partner": "",
        "copy": {
            "sk": {
                "title": "Elektroservis a B2B inžiniering (klient)",
                "period": "marec až november 2026",
                "badge": "B2B & AI citácie",
                "tab1_lbl": "B2B dopyty (týždeň)",
                "tab1_val": "22 400",
                "tab1_sub": "+38 % zobrazení",
                "tab2_lbl": "AI citácie / týždeň",
                "tab2_val": "35x",
                "tab2_sub": "+192 % nárast",
                "chart_title": "GSC & AI trend",
                "gsc_legend": "B2B dopyty GSC (zobr.)",
                "ai_legend": "AI citácie / týždeň",
                "gsc_pill": "+38 % (22 400)",
                "ai_pill": "+192 % (35x)",
                "weeks": ["13.-19. okt", "20.-26. okt", "27.10.-2.11.", "3.-9. nov", "Akt. týždeň"],
                "nums": [
                    ("882 724", "#7A50D6", "zobrazení v Google (GSC)"),
                    ("8 234", "#1DACD6", "organických kliknutí z Google"),
                    ("+192 %", "#F75940", "týždenných AI citácií (Google AI / ChatGPT)"),
                ],
                "caption": "Strategický obrat od kutilských tém k plateným B2B zákazkám (revízie VTZ, elektroprojekty, rozvádzače). Top pozície v Google: zóny v kúpeľni (poz. 1,5, CTR 15,08 %), nočný prúd (poz. 2,9, CTR 17,09 %), elektrická prípojka (poz. 3,8), revízia elektroinštalácie (poz. 5,2).",
                "source": "Zdroj: Google Search Console a AI tracking, november 2026",
            },
            "cz": {
                "title": "Elektroservis a B2B inženýring (klient)",
                "period": "březen až listopad 2026",
                "badge": "B2B & AI citace",
                "tab1_lbl": "B2B dotazy (týden)",
                "tab1_val": "22 400",
                "tab1_sub": "+38 % zobrazení",
                "tab2_lbl": "AI citace / týden",
                "tab2_val": "35x",
                "tab2_sub": "+192 % nárůst",
                "chart_title": "GSC & AI trend",
                "gsc_legend": "B2B dotazy GSC (zobr.)",
                "ai_legend": "AI citace / týden",
                "gsc_pill": "+38 % (22 400)",
                "ai_pill": "+192 % (35x)",
                "weeks": ["13.-19. říj", "20.-26. říj", "27.10.-2.11.", "3.-9. lis", "Akt. týden"],
                "nums": [
                    ("882 724", "#7A50D6", "zobrazení v Google (GSC)"),
                    ("8 234", "#1DACD6", "organických kliků z Google"),
                    ("+192 %", "#F75940", "týdenních AI citací (Google AI / ChatGPT)"),
                ],
                "caption": "Strategický obrat od kutilských témat k placeným B2B zakázkám (revize VTZ, elektroprojekty, rozvaděče). Top pozice v Google: zóny v koupelně (poz. 1,5, CTR 15,08 %), noční proud (poz. 2,9, CTR 17,09 %), elektrická přípojka (poz. 3,8), revize elektroinstalace (poz. 5,2).",
                "source": "Zdroj: Google Search Console a AI tracking, listopad 2026",
            },
            "en": {
                "title": "Electrical service & B2B engineering (client)",
                "period": "March to November 2026",
                "badge": "B2B & AI citations",
                "tab1_lbl": "B2B queries (weekly)",
                "tab1_val": "22 400",
                "tab1_sub": "+38% impressions",
                "tab2_lbl": "AI citations / week",
                "tab2_val": "35x",
                "tab2_sub": "+192% growth",
                "chart_title": "GSC & AI trend",
                "gsc_legend": "B2B GSC queries (impr.)",
                "ai_legend": "AI citations / week",
                "gsc_pill": "+38% (22 400)",
                "ai_pill": "+192% (35x)",
                "weeks": ["Oct 13-19", "Oct 20-26", "Oct 27-Nov 2", "Nov 3-9", "Current wk"],
                "nums": [
                    ("882,724", "#7A50D6", "impressions in Google (GSC)"),
                    ("8,234", "#1DACD6", "organic clicks from Google"),
                    ("+192%", "#F75940", "weekly AI citations (Google AI / ChatGPT)"),
                ],
                "caption": "Strategic pivot from DIY guides to high-margin B2B engineering (inspections, electrical design, switchboards). Top Google rankings: bathroom safety zones (pos. 1.5, CTR 15.08%), off-peak tariff (pos. 2.9, CTR 17.09%), electrical connection (pos. 3.8), inspection (pos. 5.2).",
                "source": "Source: Google Search Console and AI tracking, November 2026",
            },
        },
    },
    "energomonitor": {
        "gsc_vals": [0.485, 0.563, 0.652, 0.755, 0.869],
        "ai_vals": [0.165, 0.289, 0.456, 0.621, 0.869],
        "partner": "flamia",
        "copy": {
            "sk": {
                "title": "E-shop so smart meracími zariadeniami (klient)",
                "period": "január až november 2026",
                "badge": "s Flamia Studio",
                "tab1_lbl": "IoT & hardvér (týždeň)",
                "tab1_val": "680",
                "tab1_sub": "+79 % zobrazení",
                "tab2_lbl": "AI citácie / týždeň",
                "tab2_val": "21x",
                "tab2_sub": "+425 % nárast",
                "chart_title": "GSC & AI trend",
                "gsc_legend": "IoT & hardvér GSC (zobr.)",
                "ai_legend": "AI citácie / týždeň",
                "gsc_pill": "+79 % (680)",
                "ai_pill": "+425 % (21x)",
                "weeks": ["13.-19. okt", "20.-26. okt", "27.10.-2.11.", "3.-9. nov", "Akt. týždeň"],
                "nums": [
                    ("2 400", "#7A50D6", "zobrazení v SERP (+79 % týždenne)"),
                    ("9,8", "#1DACD6", "priemerná pozícia brandu (1 120 KW)"),
                    ("+425 %", "#F75940", "AI citácií týždenne (prvé zákazky v reworku)"),
                ],
                "caption": "E-shop s produktmi na smart monitoring elektriny, plynu a vody (SK/CZ/DE). Technické SEO, hĺbkové popisy hardvéru a 1 120 kľúčových slov v univerze. Prvé zákazky prišli ešte pred dokončením projektu, aktuálne +425 % rast citácií v technických AI odpovediach.",
                "source": "Zdroj: Google Search Console a AI tracking, november 2026",
            },
            "cz": {
                "title": "E-shop s chytrými měřicími zařízeními (klient)",
                "period": "leden až listopad 2026",
                "badge": "s Flamia Studio",
                "tab1_lbl": "IoT & hardware (týden)",
                "tab1_val": "680",
                "tab1_sub": "+79 % zobrazení",
                "tab2_lbl": "AI citace / týden",
                "tab2_val": "21x",
                "tab2_sub": "+425 % nárůst",
                "chart_title": "GSC & AI trend",
                "gsc_legend": "IoT & hardware GSC (zobr.)",
                "ai_legend": "AI citace / týden",
                "gsc_pill": "+79 % (680)",
                "ai_pill": "+425 % (21x)",
                "weeks": ["13.-19. říj", "20.-26. říj", "27.10.-2.11.", "3.-9. lis", "Akt. týden"],
                "nums": [
                    ("2 400", "#7A50D6", "zobrazení v SERP (+79 % týdně)"),
                    ("9,8", "#1DACD6", "průměrná pozice brandu (1 120 KW)"),
                    ("+425 %", "#F75940", "AI citací týdně (první zakázky v reworku)"),
                ],
                "caption": "E-shop s produkty pro chytré monitorování elektřiny, plynu a vody (SK/CZ/DE). Technické SEO, hloubkové popisy hardwaru a 1 120 klíčových slov v univerzu. První objednávky přišly ještě před dokončením projektu, aktuálně +425 % růst citací v technických AI odpovědích.",
                "source": "Zdroj: Google Search Console a AI tracking, listopad 2026",
            },
            "en": {
                "title": "Smart metering & IoT hardware e-shop (client)",
                "period": "January to November 2026",
                "badge": "with Flamia Studio",
                "tab1_lbl": "IoT & hardware (weekly)",
                "tab1_val": "680",
                "tab1_sub": "+79% impressions",
                "tab2_lbl": "AI citations / week",
                "tab2_val": "21x",
                "tab2_sub": "+425% growth",
                "chart_title": "GSC & AI trend",
                "gsc_legend": "IoT & hardware GSC (impr.)",
                "ai_legend": "AI citations / week",
                "gsc_pill": "+79% (680)",
                "ai_pill": "+425% (21x)",
                "weeks": ["Oct 13-19", "Oct 20-26", "Oct 27-Nov 2", "Nov 3-9", "Current wk"],
                "nums": [
                    ("2,400", "#7A50D6", "SERP impressions (+79% weekly)"),
                    ("9.8", "#1DACD6", "average brand position (1,120 KWs)"),
                    ("+425%", "#F75940", "weekly AI citations (orders during rework)"),
                ],
                "caption": "Smart metering e-shop for electricity, gas, and water monitoring (SK/CZ/DE). Technical SEO, deep hardware copy, and 1,120 mapped keywords. Initial organic orders arrived before the rework finished, with +425% growth in technical AI assistant citations.",
                "source": "Source: Google Search Console and AI tracking, November 2026",
            },
        },
    },
}


def render_boris_case_card(key: str, market: str) -> str:
    cfg = _CARDS[key]
    c = cfg["copy"][market]
    svg = _build_smooth_svg(
        uid=f"{key}_{market}",
        gsc_vals=cfg["gsc_vals"],
        ai_vals=cfg["ai_vals"],
        week_labels=c["weeks"],
        gsc_legend=c["gsc_legend"],
        ai_legend=c["ai_legend"],
        gsc_pill=c["gsc_pill"],
        ai_pill=c["ai_pill"],
        aria_label=c["title"],
    )
    if cfg["partner"] == "flamia":
        badge_html = (
            f'<span class="project-tag tag-violet" style="white-space:nowrap; flex-shrink:0;">'
            f'<a href="https://flamia.studio" target="_blank" rel="noopener noreferrer" style="color:inherit;">'
            f'{html.escape(c["badge"])}</a></span>'
        )
    else:
        badge_html = f'<span class="project-tag tag-violet" style="white-space:nowrap; flex-shrink:0;">{html.escape(c["badge"])}</span>'

    nums_html = "".join(
        f'<div class="rs-num"><strong style="color:{col};">{val}</strong><span>{lbl}</span></div>'
        for val, col, lbl in c["nums"]
    )
    return f"""
<div class="project-card card-hover">
  <div class="project-card-body">
    <div class="rs-head">
      <div><h3>{html.escape(c["title"])}</h3><span class="rs-period">{html.escape(c["period"])}</span></div>
      {badge_html}
    </div>
    <div class="cs-chart-card" style="margin:14px 0 16px;">
      <div class="cs-gsc-topbar">
        <div class="cs-gsc-tabs">
          <div class="cs-gsc-tab impr">
            <span class="cs-gsc-lbl"><span class="dot dot-violet"></span>{html.escape(c["tab1_lbl"])}</span>
            <strong>{html.escape(c["tab1_val"])}</strong>
            <small style="color:var(--brand-primary-deep);">{html.escape(c["tab1_sub"])}</small>
          </div>
          <div class="cs-gsc-tab clicks" style="border-top-color:var(--brand-warm);">
            <span class="cs-gsc-lbl"><span class="dot" style="background:var(--brand-warm);"></span>{html.escape(c["tab2_lbl"])}</span>
            <strong>{html.escape(c["tab2_val"])}</strong>
            <small style="color:var(--brand-warm-deep);">{html.escape(c["tab2_sub"])}</small>
          </div>
        </div>
        <div class="cs-gsc-title">{html.escape(c["chart_title"])}</div>
      </div>
      <div class="cs-chart-body">{svg}</div>
    </div>
    <div class="rs-nums" style="margin-bottom:14px;">{nums_html}</div>
    <p>{html.escape(c["caption"])}</p>
    <p class="rs-source" style="margin-top:auto; padding-top:10px;">{html.escape(c["source"])}</p>
  </div>
</div>"""
