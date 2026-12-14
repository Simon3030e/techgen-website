# -*- coding: utf-8 -*-
"""
Anonymous Case Study: E-shop s oblecenim a doplnkami (May to November 2026).
Data sourced directly from Google Search Console (overall + generativeAi).
FORBIDDEN: U+2014 em dash, U+2013 en dash.
"""
from __future__ import annotations

import html
import math
from datetime import date, timedelta

# Verified daily Google Search Console totals: (YYYY-MM-DD, clicks, impressions)
OVERALL_DAILY: list[tuple[str, int, int]] = [["2026-05-01", 6, 409], ["2026-05-02", 9, 621], ["2026-05-03", 11, 785], ["2026-05-04", 15, 606], ["2026-05-05", 9, 655], ["2026-05-06", 5, 681], ["2026-05-07", 11, 408], ["2026-05-08", 2, 434], ["2026-05-09", 8, 427], ["2026-05-10", 2, 473], ["2026-05-11", 5, 461], ["2026-05-12", 8, 402], ["2026-05-13", 3, 467], ["2026-05-14", 8, 504], ["2026-05-15", 3, 298], ["2026-05-16", 9, 407], ["2026-05-17", 4, 384], ["2026-05-18", 6, 436], ["2026-05-19", 5, 398], ["2026-05-20", 10, 464], ["2026-05-21", 4, 485], ["2026-05-22", 6, 457], ["2026-05-23", 2, 371], ["2026-05-24", 8, 587], ["2026-05-25", 11, 473], ["2026-05-26", 10, 458], ["2026-05-27", 5, 458], ["2026-05-28", 2, 397], ["2026-05-29", 3, 450], ["2026-05-30", 1, 259], ["2026-05-31", 8, 349], ["2026-06-01", 6, 473], ["2026-06-02", 5, 327], ["2026-06-03", 4, 470], ["2026-06-04", 2, 346], ["2026-06-05", 3, 295], ["2026-06-06", 2, 231], ["2026-06-07", 2, 403], ["2026-06-08", 5, 283], ["2026-06-09", 2, 315], ["2026-06-10", 4, 368], ["2026-06-11", 7, 364], ["2026-06-12", 3, 286], ["2026-06-13", 3, 305], ["2026-06-14", 4, 348], ["2026-06-15", 6, 442], ["2026-06-16", 2, 312], ["2026-06-17", 3, 463], ["2026-06-18", 8, 345], ["2026-06-19", 4, 332], ["2026-06-20", 2, 311], ["2026-06-21", 2, 313], ["2026-06-22", 5, 359], ["2026-06-23", 3, 316], ["2026-06-24", 0, 329], ["2026-06-25", 4, 302], ["2026-06-26", 3, 403], ["2026-06-27", 1, 262], ["2026-06-28", 5, 296], ["2026-06-29", 1, 305], ["2026-06-30", 3, 262], ["2026-07-01", 1, 489], ["2026-07-02", 0, 345], ["2026-07-03", 3, 304], ["2026-07-04", 6, 308], ["2026-07-05", 4, 387], ["2026-07-06", 14, 440], ["2026-07-07", 3, 339], ["2026-07-08", 4, 365], ["2026-07-09", 3, 350], ["2026-07-10", 6, 356], ["2026-07-11", 4, 298], ["2026-07-12", 7, 323], ["2026-07-13", 7, 405], ["2026-07-14", 1, 307], ["2026-07-15", 4, 346], ["2026-07-16", 3, 360], ["2026-07-17", 3, 272], ["2026-07-18", 5, 262], ["2026-07-19", 2, 384], ["2026-07-20", 5, 329], ["2026-07-21", 4, 293], ["2026-07-22", 4, 410], ["2026-07-23", 7, 433], ["2026-07-24", 2, 310], ["2026-07-25", 5, 316], ["2026-07-26", 3, 307], ["2026-07-27", 4, 429], ["2026-07-28", 9, 301], ["2026-07-29", 4, 396], ["2026-07-30", 2, 372], ["2026-07-31", 5, 254], ["2026-08-01", 3, 289], ["2026-08-02", 3, 323], ["2026-08-03", 3, 367], ["2026-08-04", 6, 339], ["2026-08-05", 1, 268], ["2026-08-06", 2, 340], ["2026-08-07", 0, 363], ["2026-08-08", 5, 343], ["2026-08-09", 3, 333], ["2026-08-10", 4, 453], ["2026-08-11", 6, 345], ["2026-08-12", 4, 504], ["2026-08-13", 5, 470], ["2026-08-14", 0, 321], ["2026-08-15", 4, 326], ["2026-08-16", 8, 427], ["2026-08-17", 5, 423], ["2026-08-18", 7, 479], ["2026-08-19", 6, 480], ["2026-08-20", 9, 486], ["2026-08-21", 3, 420], ["2026-08-22", 5, 381], ["2026-08-23", 5, 457], ["2026-08-24", 10, 510], ["2026-08-25", 9, 432], ["2026-08-26", 9, 513], ["2026-08-27", 6, 454], ["2026-08-28", 5, 432], ["2026-08-29", 2, 355], ["2026-08-30", 4, 379], ["2026-08-31", 10, 522], ["2026-09-01", 5, 373], ["2026-09-02", 4, 499], ["2026-09-03", 2, 492], ["2026-09-04", 7, 588], ["2026-09-05", 6, 461], ["2026-09-06", 14, 552], ["2026-09-07", 7, 568], ["2026-09-08", 7, 426], ["2026-09-09", 2, 616], ["2026-09-10", 18, 656], ["2026-09-11", 12, 694], ["2026-09-12", 16, 676], ["2026-09-13", 16, 738], ["2026-09-14", 19, 695], ["2026-09-15", 8, 531], ["2026-09-16", 8, 541], ["2026-09-17", 7, 620], ["2026-09-18", 8, 592], ["2026-09-19", 6, 477], ["2026-09-20", 14, 622], ["2026-09-21", 24, 953], ["2026-09-22", 11, 772], ["2026-09-23", 15, 834], ["2026-09-24", 12, 737], ["2026-09-25", 13, 611], ["2026-09-26", 3, 548], ["2026-09-27", 13, 620], ["2026-09-28", 6, 561], ["2026-09-29", 9, 492], ["2026-09-30", 3, 517], ["2026-10-01", 5, 597], ["2026-10-02", 4, 536], ["2026-10-03", 5, 467], ["2026-10-04", 4, 534], ["2026-10-05", 6, 621], ["2026-10-06", 8, 541], ["2026-10-07", 6, 549], ["2026-10-08", 5, 600], ["2026-10-09", 9, 573], ["2026-10-10", 5, 578], ["2026-10-11", 9, 681], ["2026-10-12", 17, 690], ["2026-10-13", 12, 731], ["2026-10-14", 6, 750], ["2026-10-15", 6, 680], ["2026-10-16", 10, 617], ["2026-10-17", 11, 584], ["2026-10-18", 8, 650], ["2026-10-19", 7, 704], ["2026-10-20", 8, 770], ["2026-10-21", 2, 599], ["2026-10-22", 6, 660], ["2026-10-23", 4, 569], ["2026-10-24", 8, 468], ["2026-10-25", 8, 735], ["2026-10-26", 6, 679], ["2026-10-27", 7, 795], ["2026-10-28", 6, 777], ["2026-10-29", 12, 727], ["2026-10-30", 13, 715], ["2026-10-31", 4, 676], ["2026-11-01", 9, 766], ["2026-11-02", 12, 881], ["2026-11-03", 6, 795], ["2026-11-04", 11, 871], ["2026-11-05", 3, 870], ["2026-11-06", 7, 926], ["2026-11-07", 7, 789], ["2026-11-08", 11, 1061], ["2026-11-09", 11, 985], ["2026-11-10", 8, 911], ["2026-11-11", 13, 873], ["2026-11-12", 5, 960], ["2026-11-13", 11, 879], ["2026-11-14", 13, 756], ["2026-11-15", 15, 991], ["2026-11-16", 11, 845], ["2026-11-17", 9, 788], ["2026-11-18", 7, 724], ["2026-11-19", 4, 724], ["2026-11-20", 5, 655], ["2026-11-21", 11, 633], ["2026-11-22", 8, 845], ["2026-11-23", 11, 839], ["2026-11-24", 8, 737], ["2026-11-25", 10, 916], ["2026-11-26", 3, 928], ["2026-11-27", 11, 892], ["2026-11-28", 10, 784], ["2026-11-29", 14, 969], ["2026-11-30", 16, 1004]]

GENAI_DAILY: list[tuple[str, int, int]] = [["2026-05-18", 0, 3], ["2026-05-19", 0, 7], ["2026-05-20", 1, 3], ["2026-05-21", 0, 7], ["2026-05-22", 0, 8], ["2026-05-23", 0, 6], ["2026-05-24", 0, 4], ["2026-05-25", 3, 9], ["2026-05-26", 0, 9], ["2026-05-27", 0, 6], ["2026-05-28", 0, 3], ["2026-05-29", 0, 0], ["2026-05-30", 0, 2], ["2026-05-31", 0, 4], ["2026-06-01", 1, 7], ["2026-06-02", 0, 6], ["2026-06-03", 1, 8], ["2026-06-04", 0, 6], ["2026-06-05", 0, 3], ["2026-06-06", 0, 5], ["2026-06-07", 0, 10], ["2026-06-08", 1, 5], ["2026-06-09", 0, 5], ["2026-06-10", 0, 9], ["2026-06-11", 1, 9], ["2026-06-12", 1, 3], ["2026-06-13", 0, 5], ["2026-06-14", 0, 7], ["2026-06-15", 0, 12], ["2026-06-16", 1, 7], ["2026-06-17", 0, 12], ["2026-06-18", 0, 16], ["2026-06-19", 1, 11], ["2026-06-20", 0, 8], ["2026-06-21", 0, 13], ["2026-06-22", 2, 9], ["2026-06-23", 0, 6], ["2026-06-24", 0, 8], ["2026-06-25", 1, 7], ["2026-06-26", 0, 12], ["2026-06-27", 0, 4], ["2026-06-28", 0, 2], ["2026-06-29", 0, 6], ["2026-06-30", 1, 6], ["2026-07-01", 1, 5], ["2026-07-02", 0, 6], ["2026-07-03", 1, 6], ["2026-07-04", 0, 8], ["2026-07-05", 0, 1], ["2026-07-06", 0, 13], ["2026-07-07", 0, 10], ["2026-07-08", 0, 6], ["2026-07-09", 0, 5], ["2026-07-10", 1, 9], ["2026-07-11", 0, 7], ["2026-07-12", 1, 11], ["2026-07-13", 0, 16], ["2026-07-14", 0, 11], ["2026-07-15", 0, 7], ["2026-07-16", 0, 12], ["2026-07-17", 0, 9], ["2026-07-18", 2, 8], ["2026-07-19", 0, 3], ["2026-07-20", 0, 8], ["2026-07-21", 1, 12], ["2026-07-22", 0, 12], ["2026-07-23", 2, 16], ["2026-07-24", 0, 11], ["2026-07-25", 0, 9], ["2026-07-26", 0, 7], ["2026-07-27", 1, 19], ["2026-07-28", 3, 13], ["2026-07-29", 0, 13], ["2026-07-30", 0, 7], ["2026-07-31", 0, 13], ["2026-08-01", 0, 8], ["2026-08-02", 0, 9], ["2026-08-03", 1, 13], ["2026-08-04", 0, 13], ["2026-08-05", 0, 7], ["2026-08-06", 0, 5], ["2026-08-07", 0, 24], ["2026-08-08", 0, 6], ["2026-08-09", 1, 12], ["2026-08-10", 0, 10], ["2026-08-11", 0, 14], ["2026-08-12", 0, 6], ["2026-08-13", 0, 6], ["2026-08-14", 0, 7], ["2026-08-15", 1, 7], ["2026-08-16", 0, 9], ["2026-08-17", 1, 6], ["2026-08-18", 0, 15], ["2026-08-19", 0, 13], ["2026-08-20", 3, 11], ["2026-08-21", 0, 13], ["2026-08-22", 0, 6], ["2026-08-23", 0, 6], ["2026-08-24", 1, 19], ["2026-08-25", 0, 15], ["2026-08-26", 2, 14], ["2026-08-27", 1, 9], ["2026-08-28", 1, 13], ["2026-08-29", 0, 10], ["2026-08-30", 0, 9], ["2026-08-31", 0, 14], ["2026-09-01", 1, 16], ["2026-09-02", 0, 7], ["2026-09-03", 0, 12], ["2026-09-04", 1, 14], ["2026-09-05", 0, 11], ["2026-09-06", 1, 18], ["2026-09-07", 0, 11], ["2026-09-08", 0, 10], ["2026-09-09", 0, 10], ["2026-09-10", 2, 20], ["2026-09-11", 2, 18], ["2026-09-12", 2, 23], ["2026-09-13", 2, 17], ["2026-09-14", 3, 29], ["2026-09-15", 2, 13], ["2026-09-16", 0, 19], ["2026-09-17", 0, 19], ["2026-09-18", 3, 13], ["2026-09-19", 2, 15], ["2026-09-20", 2, 15], ["2026-09-21", 3, 16], ["2026-09-22", 0, 13], ["2026-09-23", 3, 26], ["2026-09-24", 1, 18], ["2026-09-25", 0, 20], ["2026-09-26", 1, 17], ["2026-09-27", 1, 19], ["2026-09-28", 2, 18], ["2026-09-29", 0, 16], ["2026-09-30", 0, 10], ["2026-10-01", 0, 18], ["2026-10-02", 0, 10], ["2026-10-03", 2, 10], ["2026-10-04", 0, 24], ["2026-10-05", 0, 14], ["2026-10-06", 2, 14], ["2026-10-07", 1, 21], ["2026-10-08", 0, 22], ["2026-10-09", 1, 18], ["2026-10-10", 1, 14], ["2026-10-11", 1, 23], ["2026-10-12", 2, 35], ["2026-10-13", 0, 41], ["2026-10-14", 2, 30], ["2026-10-15", 1, 37], ["2026-10-16", 3, 31], ["2026-10-17", 4, 26], ["2026-10-18", 3, 49], ["2026-10-19", 1, 38], ["2026-10-20", 0, 43], ["2026-10-21", 0, 26], ["2026-10-22", 1, 25], ["2026-10-23", 1, 20], ["2026-10-24", 3, 26], ["2026-10-25", 0, 23], ["2026-10-26", 1, 24], ["2026-10-27", 2, 33], ["2026-10-28", 2, 34], ["2026-10-29", 2, 36], ["2026-10-30", 3, 33], ["2026-10-31", 2, 27], ["2026-11-01", 2, 22], ["2026-11-02", 4, 31], ["2026-11-03", 0, 22], ["2026-11-04", 1, 19], ["2026-11-05", 0, 22], ["2026-11-06", 1, 30], ["2026-11-07", 0, 28], ["2026-11-08", 0, 22], ["2026-11-09", 1, 34], ["2026-11-10", 1, 29], ["2026-11-11", 1, 34], ["2026-11-12", 0, 40], ["2026-11-13", 5, 43], ["2026-11-14", 5, 34], ["2026-11-15", 5, 42], ["2026-11-16", 3, 47], ["2026-11-17", 1, 34], ["2026-11-18", 3, 29], ["2026-11-19", 2, 27], ["2026-11-20", 1, 22], ["2026-11-21", 7, 38], ["2026-11-22", 1, 24], ["2026-11-23", 2, 30], ["2026-11-24", 2, 29], ["2026-11-25", 3, 39], ["2026-11-26", 0, 31], ["2026-11-27", 4, 51], ["2026-11-28", 4, 41], ["2026-11-29", 5, 51], ["2026-11-30", 3, 35]]

COOP_START_DATE = "2026-06-24"
AI_START_DATE = "2026-05-18"
HIST_START = "2026-05-01"
HIST_END = "2026-11-30"

MILESTONE_DATES = ["2026-08-18", "2026-09-21", "2026-10-28"]

_MONTHS_SHORT = {
    "sk": {5: "Máj", 6: "Jún", 7: "Júl", 8: "Aug", 9: "Sep", 10: "Okt", 11: "Nov"},
    "cz": {5: "Kvě", 6: "Čvn", 7: "Čvc", 8: "Srp", 9: "Zář", 10: "Říj", 11: "Lis"},
    "en": {5: "May", 6: "Jun", 7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov"},
}

_COPY = {
    "sk": {
        "badge": "Case study · anonymizované",
        "title": "E-shop s oblečením a doplnkami",
        "period": "Máj až november 2026 (spolupráca od 24. 6.)",
        "gsc_title": "Google Vyhľadávanie",
        "gsc_badge": "Search Console (overall, 7d trend)",
        "ai_title": "Google AI výsledky",
        "ai_badge": "AI Mode & Overviews (generativeAi)",
        "tab_clicks_g": "Kliky (od 24. 6.)",
        "tab_impr_g": "Zobrazenia (od 24. 6.)",
        "tab_clicks_a": "AI kliky (od 24. 6.)",
        "tab_impr_a": "AI zobrazenia (od 24. 6.)",
        "coop_pill": "Začiatok spolupráce (24. 6.)",
        "g_growth": "Spolupráca: +152 % zobr.",
        "a_growth": "AI rast: +332 % zobr.",
        "ai_avail": "AI dáta od 18. 5.",
        "ax_clicks": "Kliky/d",
        "ax_impr": "Zobr./d",
        "ms": [
            ("24. 6.", "Začiatok spolupráce a technický audit", True),
            ("18. 8.", "Obsahový plán a prvé články", False),
            ("21. 9.", "Popisy kategórií a nákupní poradcovia", False),
            ("28. 10.", "Rozšírenie kľúčových slov a jesenná vlna", False),
        ],
        "kpis": [
            ("+169 %", "#1DACD6", "klikov z Google (104 na 280 mesačne)"),
            ("+152 %", "#6A3FC4", "zobrazení v Google (10 166 na 25 597)"),
            ("+509 %", "#F75940", "klikov z AI Mode/Overviews (11 na 67, CTR 6,8 %)"),
            ("88 995", "#9B6FD9", "zobrazení a 1 105 klikov od štartu spolupráce"),
        ],
        "steps": [
            ("1. Technický základ (jún)", "Vyčistenie interných odkazov na neexistujúce produkty a doplnenie chýbajúcich canonical tagov na stránkach paginácie."),
            ("2. Poradcovia a články (aug až sep)", "Príprava obsahového plánu, odborných nákupných poradcov a nových popisov hlavných produktových kategórií."),
            ("3. Sezónna vlna a AI (okt až nov)", "Rozšírenie kľúčových slov a štruktúrované odpovede, ktoré katapultovali AI kliky z 11 na 67 mesačne (+509 %)."),
        ],
        "slider_chip": "E-shop · oblečenie & doplnky",
        "slider_caption": "Po júnovom technickom audite a nasadení popisov kategórií s nákupnými poradcami narástli mesačné kliky z Google o +169 % a kliky z Google AI výsledkov o +509 %.",
        "source": "Zdroj: Google Search Console (overall + generativeAi), máj až november 2026",
        "cta": "Detail case study",
    },
    "cz": {
        "badge": "Case study · anonymizováno",
        "title": "E-shop s oblečením a doplňky",
        "period": "Květen až listopad 2026 (spolupráce od 24. 6.)",
        "gsc_title": "Google Vyhledávání",
        "gsc_badge": "Search Console (overall, 7d trend)",
        "ai_title": "Google AI výsledky",
        "ai_badge": "AI Mode & Overviews (generativeAi)",
        "tab_clicks_g": "Kliky (od 24. 6.)",
        "tab_impr_g": "Zobrazení (od 24. 6.)",
        "tab_clicks_a": "AI kliky (od 24. 6.)",
        "tab_impr_a": "AI zobrazení (od 24. 6.)",
        "coop_pill": "Začátek spolupráce (24. 6.)",
        "g_growth": "Spolupráce: +152 % zobr.",
        "a_growth": "AI růst: +332 % zobr.",
        "ai_avail": "AI data od 18. 5.",
        "ax_clicks": "Kliky/d",
        "ax_impr": "Zobr./d",
        "ms": [
            ("24. 6.", "Začátek spolupráce a technický audit", True),
            ("18. 8.", "Obsahový plán a první články", False),
            ("21. 9.", "Popisky kategorií a nákupní poradci", False),
            ("28. 10.", "Rozšíření klíčových slov a podzimní vlna", False),
        ],
        "kpis": [
            ("+169 %", "#1DACD6", "kliků z Google (104 na 280 měsíčně)"),
            ("+152 %", "#6A3FC4", "zobrazení v Google (10 166 na 25 597)"),
            ("+509 %", "#F75940", "kliků z AI Mode/Overviews (11 na 67, CTR 6,8 %)"),
            ("88 995", "#9B6FD9", "zobrazení a 1 105 kliků od startu spolupráce"),
        ],
        "steps": [
            ("1. Technický základ (červen)", "Vyčištění interních odkazů na neexistující produkty a doplnění chybějících canonical tagů na stránkách stránkování."),
            ("2. Poradci a články (srp až zář)", "Příprava obsahového plánu, odborných nákupních poradců a nových popisků hlavních produktových kategorií."),
            ("3. Podzimní vlna a AI (říj až lis)", "Rozšíření klíčových slov a strukturované odpovědi, které zvedly AI kliky z 11 na 67 měsíčně (+509 %)."),
        ],
        "slider_chip": "E-shop · oblečení & doplňky",
        "slider_caption": "Po červnovém technickém auditu a nasazení popisků kategorií s nákupními poradci narostly měsíční kliky z Google o +169 % a kliky z Google AI výsledků o +509 %.",
        "source": "Zdroj: Google Search Console (overall + generativeAi), květen až listopad 2026",
        "cta": "Detail case study",
    },
    "en": {
        "badge": "Case study · anonymized",
        "title": "Apparel and accessories e-shop",
        "period": "May to November 2026 (cooperation from June 24)",
        "gsc_title": "Google Search",
        "gsc_badge": "Search Console (overall, 7d trend)",
        "ai_title": "Google AI Results",
        "ai_badge": "AI Mode & Overviews (generativeAi)",
        "tab_clicks_g": "Clicks (from Jun 24)",
        "tab_impr_g": "Impressions (from Jun 24)",
        "tab_clicks_a": "AI clicks (from Jun 24)",
        "tab_impr_a": "AI impressions (from Jun 24)",
        "coop_pill": "Cooperation start (Jun 24)",
        "g_growth": "Since start: +152% impr.",
        "a_growth": "AI growth: +332% impr.",
        "ai_avail": "AI data from May 18",
        "ax_clicks": "Clicks/d",
        "ax_impr": "Impr./d",
        "ms": [
            ("Jun 24", "Cooperation start and technical audit", True),
            ("Aug 18", "Content roadmap and first guides", False),
            ("Sep 21", "Category copy and buying guides", False),
            ("Oct 28", "Keyword expansion and autumn wave", False),
        ],
        "kpis": [
            ("+169%", "#1DACD6", "Google clicks (104 to 280 per month)"),
            ("+152%", "#6A3FC4", "Google impressions (10,166 to 25,597)"),
            ("+509%", "#F75940", "AI Mode/Overviews clicks (11 to 67, CTR 6.8%)"),
            ("88,995", "#9B6FD9", "impressions and 1,105 clicks since start"),
        ],
        "steps": [
            ("1. Technical cleanup (Jun)", "Fixed internal links to 404 products and added self-referencing canonical tags on paginated pages."),
            ("2. Buying guides & copy (Aug to Sep)", "Built a structured content plan, buyer guides, and rewritten category descriptions."),
            ("3. Autumn wave & AI (Oct to Nov)", "Expanded keyword coverage and direct-answer blocks, lifting AI clicks from 11 to 67/mo (+509%)."),
        ],
        "slider_chip": "E-shop · apparel & accessories",
        "slider_caption": "After the June technical cleanup and deploying category copy with buying guides, monthly Google clicks grew +169% and Google AI clicks jumped +509%.",
        "source": "Source: Google Search Console (overall + generativeAi), May to November 2026",
        "cta": "Full case study",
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
    w, h = 540, 195
    pad_l, pad_r, pad_t, pad_b = 34, 42, 26, 22
    pw = w - pad_l - pad_r
    ph = h - pad_t - pad_b

    empty_before = AI_START_DATE if is_ai else None
    active_pts = [x for x in rolled if not empty_before or x[0] >= empty_before]
    max_clk = _nice_ceil(max((x[1] for x in active_pts), default=5.0) * 1.12)
    max_imp = _nice_ceil(max((x[2] for x in active_pts), default=50.0) * 1.12)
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

    line_indices = [i for i, (iso, _, _) in enumerate(rolled) if not empty_before or iso >= empty_before]
    if is_ai:
        parts.append(f'<text x="{pad_l + 3}" y="{pad_t + 12}" font-size="8" font-weight="600" fill="#80868B">{c["ai_avail"]}</text>')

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

    pill_txt = html.escape(c["coop_pill"])
    pw_pill = 132
    px = max(pad_l + 2, min(coop_x - 10, pad_l + pw - pw_pill - 102))
    parts.append(
        f'<rect x="{px:.1f}" y="2" width="{pw_pill}" height="17" rx="8.5" fill="#FDEBE8" stroke="#F75940" stroke-width="1"/>'
        f'<text x="{px + pw_pill/2:.1f}" y="13.5" text-anchor="middle" font-size="8.2" font-weight="800" fill="#C93A25">{pill_txt}</text>'
    )

    gb_txt = html.escape(c["a_growth"] if is_ai else c["g_growth"])
    gb_w = 114
    gb_x = pad_l + pw - gb_w - 2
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


def render_case_apparel_charts(market: str, prefix: str = "page") -> str:
    c = _COPY[market]
    g_svg = _build_svg(OVERALL_DAILY, market, is_ai=False, uid=f"gGrad_{prefix}_{market}")
    a_svg = _build_svg(GENAI_DAILY, market, is_ai=True, uid=f"aGrad_{prefix}_{market}")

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
          <strong>1 105</strong>
          <small>+169 %</small>
        </div>
        <div class="cs-gsc-tab impr">
          <span class="cs-gsc-lbl"><span class="dot dot-violet"></span>{c["tab_impr_g"]}</span>
          <strong>88 995</strong>
          <small>+152 %</small>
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
          <strong>169</strong>
          <small>+509 %</small>
        </div>
        <div class="cs-gsc-tab impr">
          <span class="cs-gsc-lbl"><span class="dot dot-violet"></span>{c["tab_impr_a"]}</span>
          <strong>2 955</strong>
          <small>+332 %</small>
        </div>
      </div>
      <div class="cs-gsc-title">{c["ai_title"]}</div>
    </div>
    <div class="cs-chart-body">{a_svg}</div>
  </div>
</div>
<div class="cs-milestones">{"".join(ms_html)}</div>
"""


def featured_case_study_apparel(market: str) -> str:
    c = _COPY[market]
    charts = render_case_apparel_charts(market, prefix="vys")
    kpis = "".join(
        f'<div class="cs-kpi"><strong style="color:{col};">{val}</strong><span>{lbl}</span></div>'
        for val, col, lbl in c["kpis"]
    )
    steps = "".join(
        f'<div class="cs-step"><h4>{title}</h4><p>{txt}</p></div>'
        for title, txt in c["steps"]
    )
    return f"""
<article class="project-card cs-featured" id="case-oblecenie">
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


def slider_case_study_apparel(market: str) -> str:
    c = _COPY[market]
    charts = render_case_apparel_charts(market, prefix="sld")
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
