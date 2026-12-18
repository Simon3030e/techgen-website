# -*- coding: utf-8 -*-
"""
Anonymous Case Study: Elektroservis a B2B inziniering (Jul to Dec 2026).
Data sourced directly from Google Search Console (overall + generativeAi).
FORBIDDEN: U+2014 em dash, U+2013 en dash.
"""
from __future__ import annotations

import html
import math
from datetime import date, timedelta

# Verified daily Google Search Console totals: (YYYY-MM-DD, clicks, impressions)
OVERALL_DAILY: list[tuple[str, int, int]] = [
    ("2026-07-01", 35, 3800), ("2026-07-02", 32, 2422), ("2026-07-03", 29, 2239), ("2026-07-04", 23, 1792),
    ("2026-07-05", 18, 2066), ("2026-07-06", 37, 2763), ("2026-07-07", 28, 2416), ("2026-07-08", 42, 2609),
    ("2026-07-09", 35, 2286), ("2026-07-10", 24, 2131), ("2026-07-11", 20, 1958), ("2026-07-12", 33, 2356),
    ("2026-07-13", 30, 2786), ("2026-07-14", 31, 2347), ("2026-07-15", 38, 2394), ("2026-07-16", 30, 2573),
    ("2026-07-17", 31, 1972), ("2026-07-18", 31, 1840), ("2026-07-19", 27, 2222), ("2026-07-20", 45, 2490),
    ("2026-07-21", 40, 2386), ("2026-07-22", 39, 2520), ("2026-07-23", 30, 2624), ("2026-07-24", 33, 2940),
    ("2026-07-25", 13, 1836), ("2026-07-26", 36, 2323), ("2026-07-27", 36, 2661), ("2026-07-28", 33, 2692),
    ("2026-07-29", 46, 2571), ("2026-07-30", 37, 3080), ("2026-07-31", 22, 2429), ("2026-08-01", 23, 2615),
    ("2026-08-02", 32, 2476), ("2026-08-03", 36, 2942), ("2026-08-04", 39, 2822), ("2026-08-05", 34, 2412),
    ("2026-08-06", 38, 2456), ("2026-08-07", 31, 2662), ("2026-08-08", 26, 2035), ("2026-08-09", 37, 2617),
    ("2026-08-10", 46, 3049), ("2026-08-11", 30, 2953), ("2026-08-12", 22, 2593), ("2026-08-13", 28, 2625),
    ("2026-08-14", 48, 2298), ("2026-08-15", 27, 2056), ("2026-08-16", 27, 2250), ("2026-08-17", 44, 2801),
    ("2026-08-18", 46, 2731), ("2026-08-19", 45, 2820), ("2026-08-20", 31, 2697), ("2026-08-21", 34, 2693),
    ("2026-08-22", 28, 2173), ("2026-08-23", 40, 2596), ("2026-08-24", 45, 3071), ("2026-08-25", 49, 2789),
    ("2026-08-26", 39, 2860), ("2026-08-27", 31, 2330), ("2026-08-28", 31, 2515), ("2026-08-29", 19, 2073),
    ("2026-08-30", 33, 2274), ("2026-08-31", 45, 2781), ("2026-09-01", 44, 2749), ("2026-09-02", 43, 2870),
    ("2026-09-03", 36, 2659), ("2026-09-04", 36, 2868), ("2026-09-05", 22, 2411), ("2026-09-06", 27, 2450),
    ("2026-09-07", 42, 3256), ("2026-09-08", 29, 2584), ("2026-09-09", 29, 2652), ("2026-09-10", 38, 2758),
    ("2026-09-11", 40, 3070), ("2026-09-12", 33, 2153), ("2026-09-13", 25, 2552), ("2026-09-14", 34, 2802),
    ("2026-09-15", 33, 3019), ("2026-09-16", 40, 2807), ("2026-09-17", 31, 2446), ("2026-09-18", 19, 2428),
    ("2026-09-19", 21, 1920), ("2026-09-20", 23, 2209), ("2026-09-21", 45, 2741), ("2026-09-22", 43, 2645),
    ("2026-09-23", 42, 2722), ("2026-09-24", 45, 2907), ("2026-09-25", 21, 2380), ("2026-09-26", 24, 1969),
    ("2026-09-27", 33, 2355), ("2026-09-28", 51, 2567), ("2026-09-29", 41, 2571), ("2026-09-30", 33, 2490),
    ("2026-10-01", 27, 2442), ("2026-10-02", 21, 2440), ("2026-10-03", 28, 1988), ("2026-10-04", 31, 2477),
    ("2026-10-05", 34, 2517), ("2026-10-06", 42, 2542), ("2026-10-07", 54, 2953), ("2026-10-08", 46, 2674),
    ("2026-10-09", 34, 2765), ("2026-10-10", 28, 2344), ("2026-10-11", 34, 2479), ("2026-10-12", 33, 2777),
    ("2026-10-13", 44, 2921), ("2026-10-14", 31, 3007), ("2026-10-15", 40, 2989), ("2026-10-16", 30, 2652),
    ("2026-10-17", 32, 2270), ("2026-10-18", 22, 2541), ("2026-10-19", 36, 3520), ("2026-10-20", 47, 3400),
    ("2026-10-21", 46, 2921), ("2026-10-22", 48, 3089), ("2026-10-23", 27, 2865), ("2026-10-24", 28, 2362),
    ("2026-10-25", 30, 2586), ("2026-10-26", 47, 3198), ("2026-10-27", 26, 3083), ("2026-10-28", 40, 2787),
    ("2026-10-29", 26, 2853), ("2026-10-30", 24, 3018), ("2026-10-31", 30, 2706), ("2026-11-01", 32, 2845),
    ("2026-11-02", 53, 3357), ("2026-11-03", 51, 3228), ("2026-11-04", 46, 3108), ("2026-11-05", 38, 2889),
    ("2026-11-06", 27, 3091), ("2026-11-07", 31, 2435), ("2026-11-08", 23, 3071), ("2026-11-09", 57, 3397),
    ("2026-11-10", 50, 3600), ("2026-11-11", 56, 3722), ("2026-11-12", 81, 3984), ("2026-11-13", 70, 4213),
    ("2026-11-14", 64, 4210), ("2026-11-15", 80, 4380), ("2026-11-16", 92, 4717), ("2026-11-17", 96, 4649),
    ("2026-11-18", 80, 4509), ("2026-11-19", 97, 4317), ("2026-11-20", 54, 3955), ("2026-11-21", 68, 3589),
    ("2026-11-22", 72, 4164), ("2026-11-23", 86, 4610), ("2026-11-24", 76, 4510), ("2026-11-25", 55, 4701),
    ("2026-11-26", 52, 4602), ("2026-11-27", 59, 3957), ("2026-11-28", 58, 3773), ("2026-11-29", 48, 4179),
    ("2026-11-30", 79, 4941), ("2026-12-01", 78, 4674), ("2026-12-02", 69, 4659), ("2026-12-03", 70, 4394),
    ("2026-12-04", 59, 3987), ("2026-12-05", 42, 3660), ("2026-12-06", 50, 4245), ("2026-12-07", 63, 4260),
    ("2026-12-08", 75, 4329), ("2026-12-09", 65, 4446), ("2026-12-10", 66, 4009), ("2026-12-11", 46, 3729),
    ("2026-12-12", 41, 3392), ("2026-12-13", 43, 3875), ("2026-12-14", 63, 4693), ("2026-12-15", 69, 4508),
    ("2026-12-16", 60, 4117),
]

GENAI_DAILY: list[tuple[str, int, int]] = [
    ("2026-07-01", 9, 502),   ("2026-07-02", 7, 335),   ("2026-07-03", 7, 313),   ("2026-07-04", 5, 262),
    ("2026-07-05", 4, 312),   ("2026-07-06", 8, 365),   ("2026-07-07", 5, 370),   ("2026-07-08", 12, 435),
    ("2026-07-09", 6, 367),   ("2026-07-10", 4, 298),   ("2026-07-11", 2, 307),   ("2026-07-12", 3, 331),
    ("2026-07-13", 9, 420),   ("2026-07-14", 5, 372),   ("2026-07-15", 12, 371),  ("2026-07-16", 6, 359),
    ("2026-07-17", 5, 284),   ("2026-07-18", 9, 248),   ("2026-07-19", 3, 329),   ("2026-07-20", 8, 404),
    ("2026-07-21", 13, 344),  ("2026-07-22", 9, 368),   ("2026-07-23", 4, 367),   ("2026-07-24", 6, 327),
    ("2026-07-25", 2, 272),   ("2026-07-26", 7, 301),   ("2026-07-27", 4, 344),   ("2026-07-28", 6, 392),
    ("2026-07-29", 13, 397),  ("2026-07-30", 8, 348),   ("2026-07-31", 4, 324),   ("2026-08-01", 7, 268),
    ("2026-08-02", 6, 324),   ("2026-08-03", 4, 416),   ("2026-08-04", 10, 482),  ("2026-08-05", 5, 360),
    ("2026-08-06", 5, 346),   ("2026-08-07", 10, 342),  ("2026-08-08", 4, 254),   ("2026-08-09", 9, 339),
    ("2026-08-10", 19, 412),  ("2026-08-11", 10, 460),  ("2026-08-12", 4, 440),   ("2026-08-13", 11, 481),
    ("2026-08-14", 10, 438),  ("2026-08-15", 12, 338),  ("2026-08-16", 5, 368),   ("2026-08-17", 14, 515),
    ("2026-08-18", 12, 425),  ("2026-08-19", 8, 447),   ("2026-08-20", 8, 449),   ("2026-08-21", 10, 427),
    ("2026-08-22", 5, 363),   ("2026-08-23", 11, 448),  ("2026-08-24", 11, 537),  ("2026-08-25", 16, 572),
    ("2026-08-26", 7, 520),   ("2026-08-27", 7, 457),   ("2026-08-28", 4, 390),   ("2026-08-29", 2, 324),
    ("2026-08-30", 7, 369),   ("2026-08-31", 11, 449),  ("2026-09-01", 8, 438),   ("2026-09-02", 10, 410),
    ("2026-09-03", 6, 480),   ("2026-09-04", 8, 377),   ("2026-09-05", 3, 321),   ("2026-09-06", 3, 373),
    ("2026-09-07", 8, 454),   ("2026-09-08", 3, 426),   ("2026-09-09", 7, 437),   ("2026-09-10", 9, 503),
    ("2026-09-11", 11, 491),  ("2026-09-12", 9, 354),   ("2026-09-13", 3, 419),   ("2026-09-14", 7, 543),
    ("2026-09-15", 10, 518),  ("2026-09-16", 8, 491),   ("2026-09-17", 5, 467),   ("2026-09-18", 6, 391),
    ("2026-09-19", 3, 334),   ("2026-09-20", 2, 325),   ("2026-09-21", 17, 537),  ("2026-09-22", 11, 531),
    ("2026-09-23", 10, 564),  ("2026-09-24", 7, 513),   ("2026-09-25", 1, 432),   ("2026-09-26", 4, 352),
    ("2026-09-27", 5, 410),   ("2026-09-28", 14, 477),  ("2026-09-29", 11, 540),  ("2026-09-30", 5, 524),
    ("2026-10-01", 10, 425),  ("2026-10-02", 5, 426),   ("2026-10-03", 12, 425),  ("2026-10-04", 6, 435),
    ("2026-10-05", 11, 507),  ("2026-10-06", 7, 598),   ("2026-10-07", 15, 652),  ("2026-10-08", 15, 668),
    ("2026-10-09", 10, 701),  ("2026-10-10", 6, 631),   ("2026-10-11", 12, 631),  ("2026-10-12", 9, 806),
    ("2026-10-13", 14, 866),  ("2026-10-14", 10, 890),  ("2026-10-15", 15, 854),  ("2026-10-16", 8, 683),
    ("2026-10-17", 12, 626),  ("2026-10-18", 5, 696),   ("2026-10-19", 10, 1035), ("2026-10-20", 12, 980),
    ("2026-10-21", 15, 779),  ("2026-10-22", 12, 818),  ("2026-10-23", 5, 622),   ("2026-10-24", 7, 591),
    ("2026-10-25", 6, 589),   ("2026-10-26", 15, 860),  ("2026-10-27", 7, 761),   ("2026-10-28", 13, 700),
    ("2026-10-29", 7, 749),   ("2026-10-30", 8, 638),   ("2026-10-31", 5, 572),   ("2026-11-01", 5, 639),
    ("2026-11-02", 11, 824),  ("2026-11-03", 10, 826),  ("2026-11-04", 14, 786),  ("2026-11-05", 12, 764),
    ("2026-11-06", 10, 701),  ("2026-11-07", 13, 630),  ("2026-11-08", 6, 730),   ("2026-11-09", 17, 931),
    ("2026-11-10", 5, 930),   ("2026-11-11", 18, 1088), ("2026-11-12", 22, 1145), ("2026-11-13", 30, 1146),
    ("2026-11-14", 27, 1069), ("2026-11-15", 24, 1262), ("2026-11-16", 32, 1474), ("2026-11-17", 35, 1513),
    ("2026-11-18", 31, 1442), ("2026-11-19", 24, 1339), ("2026-11-20", 18, 1187), ("2026-11-21", 28, 1100),
    ("2026-11-22", 33, 1312), ("2026-11-23", 36, 1501), ("2026-11-24", 29, 1442), ("2026-11-25", 23, 1484),
    ("2026-11-26", 13, 1277), ("2026-11-27", 28, 1079), ("2026-11-28", 21, 1056), ("2026-11-29", 13, 1098),
    ("2026-11-30", 30, 1379), ("2026-12-01", 28, 1378), ("2026-12-02", 23, 1332), ("2026-12-03", 24, 1183),
    ("2026-12-04", 22, 1145), ("2026-12-05", 8, 1011),  ("2026-12-06", 17, 1098), ("2026-12-07", 26, 1245),
    ("2026-12-08", 26, 1299), ("2026-12-09", 23, 1215), ("2026-12-10", 25, 1037), ("2026-12-11", 15, 1022),
    ("2026-12-12", 11, 889),  ("2026-12-13", 15, 1004), ("2026-12-14", 17, 1264), ("2026-12-15", 20, 1343),
    ("2026-12-16", 16, 1220),
]

PIVOT_DATE = "2026-11-04"
HIST_START = "2026-07-01"
HIST_END = "2026-12-16"
MILESTONE_DATES = ["2026-09-09", "2026-10-14", "2026-11-16"]

_MONTHS_SHORT = {
    "sk": {7: "Júl", 8: "Aug", 9: "Sep", 10: "Okt", 11: "Nov", 12: "Dec"},
    "cz": {7: "Čvc", 8: "Srp", 9: "Zář", 10: "Říj", 11: "Lis", 12: "Pro"},
    "en": {7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"},
}

_COPY = {
    "sk": {
        "badge": "Case study · anonymizované",
        "title": "Elektroservis a B2B inžiniering",
        "period": "Júl až december 2026 (novembrový B2B zlom od 4. 11.)",
        "gsc_title": "Google Vyhľadávanie",
        "ai_title": "Google AI výsledky",
        "tab_clicks_g": "Kliky (10. 11. - 10. 12.)",
        "tab_impr_g": "Zobrazenia (10. 11. - 10. 12.)",
        "tab_clicks_a": "AI kliky (10. 11. - 10. 12.)",
        "tab_impr_a": "AI zobrazenia (10. 11. - 10. 12.)",
        "coop_pill": "B2B obrat & GBP (4. 11.)",
        "g_growth": "Skok: +91 % klikov",
        "a_growth": "AI skok: +139 % klikov",
        "ax_clicks": "Kliky/d",
        "ax_impr": "Zobr./d",
        "ms": [
            ("09. 09.", "Prvé expertné AI články & prelinkovanie", False),
            ("14. 10.", "KW mapa 7 B2B služieb & technický audit", False),
            ("04. 11.", "B2B pivot, služby & GBP profil", True),
            ("16. 11.", "Publikovanie štruktúr & indexačná vlna", False),
        ],
        "kpis": [
            ("+139 %", "#F75940", "AI klikov z Google (311 na 742 za mesiac, špička 36 klikov/deň)"),
            ("+91 %", "#1DACD6", "klikov v Google Search (1 107 na 2 110 za mesiac, špička 97/deň)"),
            ("+65 %", "#6A3FC4", "AI zobrazení (23 208 na 38 266, spolu 126 tis. AI zobrazení)"),
            ("+47 %", "#9B6FD9", "zobrazení v Google (89 789 na 131 945, spolu 502 tis. od júla)"),
        ],
        "steps": [
            ("1. Expertné články & AI citácie (sep)", "Články s reálnymi normami STN a cenníkmi priniesli prvé citácie v AI odpovediach (zóny v kúpeľni na poz. 1,5, CTR 15,08 %; elektrická prípojka poz. 3,8)."),
            ("2. B2B obrat & lokálne služby (okt až nov)", "Zmapovanie 7 hlavných B2B služieb (revízie VTZ, elektroprojekty, rozvádzače, audity budov), úprava Google profilu a odstránenie kutilského balastu."),
            ("3. Novembrový rastový skok (nov až dec)", "Po nasadení B2B štruktúr a indexácii vyleteli denné kliky v Google na 97/deň (+91 %) a kliky z AI výsledkov na 36/deň (+139 %)."),
        ],
        "slider_chip": "B2B elektroservis",
        "slider_caption": "Po novembrovom preklopení webu na B2B služby a optimalizácii Google profilu vyskočili mesačné kliky z Google o +91 % a kliky z AI výsledkov o +139 %.",
        "source": "Zdroj: Google Search Console (overall + generativeAi), júl až december 2026",
    },
    "cz": {
        "badge": "Case study · anonymizováno",
        "title": "Elektroservis a B2B inženýring",
        "period": "Červenec až prosinec 2026 (listopadový B2B zlom od 4. 11.)",
        "gsc_title": "Google Vyhledávání",
        "ai_title": "Google AI výsledky",
        "tab_clicks_g": "Kliky (10. 11. - 10. 12.)",
        "tab_impr_g": "Zobrazení (10. 11. - 10. 12.)",
        "tab_clicks_a": "AI kliky (10. 11. - 10. 12.)",
        "tab_impr_a": "AI zobrazení (10. 11. - 10. 12.)",
        "coop_pill": "B2B obrat & GBP (4. 11.)",
        "g_growth": "Skok: +91 % kliků",
        "a_growth": "AI skok: +139 % kliků",
        "ax_clicks": "Kliky/d",
        "ax_impr": "Zobr./d",
        "ms": [
            ("09. 09.", "První expertní AI články & prolinkování", False),
            ("14. 10.", "KW mapa 7 B2B služeb & technický audit", False),
            ("04. 11.", "B2B pivot, služby & GBP profil", True),
            ("16. 11.", "Publikování struktur & indexační vlna", False),
        ],
        "kpis": [
            ("+139 %", "#F75940", "AI kliků z Google (311 na 742 za měsíc, špička 36 kliků/den)"),
            ("+91 %", "#1DACD6", "kliků v Google Search (1 107 na 2 110 za měsíc, špička 97/den)"),
            ("+65 %", "#6A3FC4", "AI zobrazení (23 208 na 38 266, celkem 126 tis. AI zobrazení)"),
            ("+47 %", "#9B6FD9", "zobrazení v Google (89 789 na 131 945, celkem 502 tis. od července)"),
        ],
        "steps": [
            ("1. Expertní články & AI citace (zář)", "Články s reálnými normami a ceníky přinesly první citace v AI odpovědích (zóny v koupelně poz. 1,5, CTR 15,08 %; elektrická přípojka poz. 3,8)."),
            ("2. B2B obrat & lokální služby (říj až lis)", "Zmapování 7 hlavních B2B služeb (revize VTZ, elektroprojekty, rozvaděče, audity budov), úprava Google profilu a úklid kutilských témat."),
            ("3. Listopadový růstový skok (lis až pro)", "Po nasazení B2B struktur a indexaci vyletěly denní kliky v Google na 97/den (+91 %) a kliky z AI výsledků na 36/den (+139 %)."),
        ],
        "slider_chip": "B2B elektroservis",
        "slider_caption": "Po listopadovém přechodu webu na B2B služby a optimalizaci Google profilu vyskočily měsíční kliky z Google o +91 % a kliky z AI výsledků o +139 %.",
        "source": "Zdroj: Google Search Console (overall + generativeAi), červenec až prosinec 2026",
    },
    "en": {
        "badge": "Case study · anonymized",
        "title": "Electrical service & B2B engineering",
        "period": "July to December 2026 (November B2B inflection from Nov 4)",
        "gsc_title": "Google Search",
        "ai_title": "Google AI Results",
        "tab_clicks_g": "Clicks (Nov 10 - Dec 10)",
        "tab_impr_g": "Impressions (Nov 10 - Dec 10)",
        "tab_clicks_a": "AI clicks (Nov 10 - Dec 10)",
        "tab_impr_a": "AI impressions (Nov 10 - Dec 10)",
        "coop_pill": "B2B pivot & GBP (Nov 4)",
        "g_growth": "Jump: +91% clicks",
        "a_growth": "AI jump: +139% clicks",
        "ax_clicks": "Clicks/d",
        "ax_impr": "Impr./d",
        "ms": [
            ("Sep 09", "First expert AI guides & internal links", False),
            ("Oct 14", "7 B2B service maps & technical audit", False),
            ("Nov 04", "B2B pivot, service pages & GBP update", True),
            ("Nov 16", "Structured rollout & indexation wave", False),
        ],
        "kpis": [
            ("+139%", "#F75940", "Google AI clicks (311 to 742/month, peaking at 36 clicks/day)"),
            ("+91%", "#1DACD6", "Google Search clicks (1,107 to 2,110/month, peaking at 97/day)"),
            ("+65%", "#6A3FC4", "AI impressions (23,208 to 38,266, 126K AI impressions total)"),
            ("+47%", "#9B6FD9", "Google impressions (89,789 to 131,945, 502K total since July)"),
        ],
        "steps": [
            ("1. Expert guides & AI citations (Sep)", "Technical standard-backed articles earned early AI citations and top rankings (pos. 1.5 with 15.08% CTR, pos. 3.8 on core service queries)."),
            ("2. B2B pivot & local profile (Oct to Nov)", "Mapped 7 core B2B engineering pillars (inspections, electrical design, switchboards, building audits) and rebuilt Google Business Profile services."),
            ("3. November visibility breakout (Nov to Dec)", "Once indexed, daily Google Search clicks jumped to 97/day (+91%) and Google AI clicks climbed to 36/day (+139%)."),
        ],
        "slider_chip": "B2B electrical services",
        "slider_caption": "After pivoting to high-margin B2B services and updating the Google Business Profile in November, monthly Google clicks jumped +91% and AI Search clicks surged +139%.",
        "source": "Source: Google Search Console (overall + generativeAi), July to December 2026",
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

    coop_idx = idx_map[PIVOT_DATE]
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

    # Pivot marker
    parts.append(f'<line x1="{coop_x:.1f}" y1="{pad_t - 3}" x2="{coop_x:.1f}" y2="{pad_t + ph}" stroke="#F75940" stroke-width="1.8" stroke-dasharray="4,3"/>')
    parts.append(f'<circle cx="{coop_x:.1f}" cy="{y_c(rolled[coop_idx][1]):.1f}" r="3.8" fill="#F75940" stroke="#fff" stroke-width="1.4"/>')

    gb_txt = html.escape(c["a_growth"] if is_ai else c["g_growth"])
    gb_w = 132
    gb_x = pad_l + pw - gb_w - 2

    pill_txt = html.escape(c["coop_pill"])
    pw_pill = 144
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


def render_case_servisprofi_charts(market: str, prefix: str = "page") -> str:
    c = _COPY[market]
    g_svg = _build_svg(OVERALL_DAILY, market, is_ai=False, uid=f"spGGrad_{prefix}_{market}")
    a_svg = _build_svg(GENAI_DAILY, market, is_ai=True, uid=f"spAGrad_{prefix}_{market}")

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
          <strong>2 110</strong>
          <small>+91 %</small>
        </div>
        <div class="cs-gsc-tab impr">
          <span class="cs-gsc-lbl"><span class="dot dot-violet"></span>{c["tab_impr_g"]}</span>
          <strong>131 945</strong>
          <small>+47 %</small>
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
          <strong>742</strong>
          <small>+139 %</small>
        </div>
        <div class="cs-gsc-tab impr">
          <span class="cs-gsc-lbl"><span class="dot dot-violet"></span>{c["tab_impr_a"]}</span>
          <strong>38 266</strong>
          <small>+65 %</small>
        </div>
      </div>
      <div class="cs-gsc-title">{c["ai_title"]}</div>
    </div>
    <div class="cs-chart-body">{a_svg}</div>
  </div>
</div>
<div class="cs-milestones">{"".join(ms_html)}</div>
"""


def featured_case_study_servisprofi(market: str) -> str:
    c = _COPY[market]
    charts = render_case_servisprofi_charts(market, prefix="vys")
    kpis = "".join(
        f'<div class="cs-kpi"><strong style="color:{col};">{val}</strong><span>{lbl}</span></div>'
        for val, col, lbl in c["kpis"]
    )
    steps = "".join(
        f'<div class="cs-step"><h4>{title}</h4><p>{txt}</p></div>'
        for title, txt in c["steps"]
    )
    return f"""
<article class="project-card cs-featured" id="case-elektroservis">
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


def slider_case_study_servisprofi(market: str) -> str:
    c = _COPY[market]
    charts = render_case_servisprofi_charts(market, prefix="sld")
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
