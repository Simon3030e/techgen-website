# -*- coding: utf-8 -*-
"""
OpenAI / ChatGPT Product Feed generator for Nokto Studio.

Follows the OpenAI Commerce Product Feed Schema:
https://developers.openai.com/commerce/specs/file-upload/products

Generates:
  - feeds/products.jsonl      (SK/CZ primary catalog in EUR)
  - feeds/products.csv        (SK/CZ CSV version)
  - feeds/products-us.jsonl   (US/EN standard OpenAI format in USD)
  - feeds/products-us.csv     (US/EN CSV version)
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

BASE = "https://noktostudio.com"
IMAGE_DEFAULT = f"{BASE}/assets/img/og-cover.png"
BRAND = "Nokto Studio"
SELLER_NAME = "Nokto Studio"

# Catalog items: (item_id, group_id, variant_dict, title_sk, desc_sk, price_eur,
#                 url_sk, category, title_en, desc_en, price_usd, url_en)
CATALOG: list[dict] = [
    # 1. SEO Retainers (3 variants in one group)
    {
        "item_id": "NOKTO-SEO-RET-180",
        "group_id": "NOKTO-SEO-RETAINER",
        "variant_dict": {"balicek": "Zaklad (180 EUR/mes)", "trh": "SK/CZ"},
        "variant_dict_en": {"tier": "Starter (250 USD/mo)", "market": "US/Global"},
        "title": "SEO a GEO mesacny retainer Zaklad - technicke SEO, Google Mapy a ChatGPT viditelnost",
        "desc": "Mesacny SEO retainer bez viazanosti pre mensi firemny web alebo zacinajuci e-shop. Zahranuje technicku optimalizaciu, on-page SEO, nastavenie Google Firemneho Profilu, GEO optimalizaciu pre ChatGPT a meranie citacii v Google AI Overviews. Vstupny audit zdarma v cene.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/cennik/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Monthly SEO & GEO Retainer Starter - Technical SEO, Maps & ChatGPT Visibility",
        "desc_en": "No-lock-in monthly SEO retainer for small business websites. Includes technical SEO fixes, on-page optimization, Google Business Profile maintenance, GEO visibility in ChatGPT, AI Overviews citation tracking, and a monthly 30-minute reporting call.",
        "price_usd": "250.00 USD",
        "url_en": f"{BASE}/en/pricing/",
    },
    {
        "item_id": "NOKTO-SEO-RET-220",
        "group_id": "NOKTO-SEO-RETAINER",
        "variant_dict": {"balicek": "Rast (220 EUR/mes)", "trh": "SK/CZ"},
        "variant_dict_en": {"tier": "Growth (450 USD/mo)", "market": "US/Global"},
        "title": "SEO a GEO mesacny retainer Rast - obsahove stranky, linkbuilding a AI odporucania",
        "desc": "Najcastejsia volba pre rastuce firmy a e-shopy. Obsahuje vsetko z balicka Zaklad plus tvorbu novych obsahovych stranok podla prieskumu klucovych slov, interne prelinkovanie, linkbuilding, analyzu konkurencie a podrobne meranie citacii v ChatGPT a Google AI.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/cennik/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Monthly SEO & GEO Retainer Growth - Content Expansion, Link Building & AI Search",
        "desc_en": "Most popular monthly retainer for growing companies and e-commerce stores. Includes everything in Starter plus high-intent content creation, internal linking architecture, backlink outreach, competitor gap tracking, and ChatGPT citation optimization.",
        "price_usd": "450.00 USD",
        "url_en": f"{BASE}/en/pricing/",
    },
    {
        "item_id": "NOKTO-SEO-RET-290",
        "group_id": "NOKTO-SEO-RETAINER",
        "variant_dict": {"balicek": "Autorita (290 EUR/mes)", "trh": "SK/CZ"},
        "variant_dict_en": {"tier": "Authority (750 USD/mo)", "market": "US/Global"},
        "title": "SEO a GEO mesacny retainer Autorita - komplexna expanzia tem, PR a prioritny servis",
        "desc": "Komplexny mesacny retainer pre konkurencne odvetvia a vacsie e-shopy. Systematicka expanzia tematickych klastrov, budovanie entita a autority v ChatGPT a Gemini, aktivny linkbuilding z overenych medii, pokrocily AI reporting a 60-minutova mesacna konzultacia.",
        "price_eur": "290.00 EUR",
        "url_sk": f"{BASE}/sk/cennik/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Monthly SEO & GEO Retainer Authority - Full Topical Expansion, Digital PR & Priority",
        "desc_en": "Full-scale SEO and GEO retainer for competitive industries and e-commerce brands. Covers custom topical cluster expansion, entity authority building for ChatGPT and Gemini, digital PR link building, advanced AI visibility analytics, and 60-minute strategy calls.",
        "price_usd": "750.00 USD",
        "url_en": f"{BASE}/en/pricing/",
    },

    # 2. SEO Audits & Keyword Research
    {
        "item_id": "NOKTO-AUDIT-WEB-180",
        "group_id": "NOKTO-SEO-AUDIT",
        "variant_dict": {"typ": "Firemny web", "rozsah": "40+ bodov"},
        "variant_dict_en": {"scope": "Business Website (40+ checkpoints)"},
        "title": "Detailny 40-bodovy technicky a obsahovy SEO audit firemneho webu",
        "desc": "Komplexny 40-bodovy SEO audit firemneho webu do 7 az 10 pracovnych dni. Kontrola indexacie, Core Web Vitals, kanonizacie, strukturovanych dat, duplicity, kanibalizacie, 30 az 100 klucovych slov z Marketing Minera, analyza 3 konkurentov a akcny plan s prioritami.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-audit/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "40-Point Technical & Content SEO Audit for Business Websites",
        "desc_en": "Comprehensive 40-point SEO audit delivered in 7 to 10 business days. Covers crawlability, Core Web Vitals, canonicals, JSON-LD schema, keyword cannibalization, 30 to 100 prioritized keywords, top 3 competitor gap analysis, and a developer-ready action plan.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#audit",
    },
    {
        "item_id": "NOKTO-AUDIT-ESHOP-240",
        "group_id": "NOKTO-SEO-AUDIT",
        "variant_dict": {"typ": "E-shop", "rozsah": "Shoptet / WooCommerce / Custom"},
        "variant_dict_en": {"scope": "E-commerce Store (Shoptet / WooCommerce / Shopify)"},
        "title": "Detailny SEO audit e-shopu - filtre, kategorie, produkty a Google Merchant feed",
        "desc": "Hlbkovy audit e-shopu pre Shoptet, WooCommerce, Shopify alebo vlastne riesenie. Odhalenie duplicitnych parametrickych URL z filtrov, tenkych kategorii, chyb v Product JSON-LD scheme, pomaleho LCP a zamietnutych produktov v Google Merchant Center.",
        "price_eur": "240.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-audit/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Deep E-Commerce SEO Audit - Faceted Filters, Categories & Product Feeds",
        "desc_en": "Full technical and architectural SEO audit for online stores on Shopify, WooCommerce, Shoptet, or custom stacks. Identifies duplicate filter URLs, thin category pages, missing Product schema, LCP speed bottlenecks, and Google Merchant Center feed errors.",
        "price_usd": "390.00 USD",
        "url_en": f"{BASE}/en/services/#eshop",
    },
    {
        "item_id": "NOKTO-AKW-220",
        "title": "Hlbkova analyza klucovych slov (AKW) s 3-vrstvovym query fan-outom",
        "desc": "Kompletna analyza klucovych slov z Marketing Minera, Search Console a autocomplete zdrojov. Klasifikacia zamerov zakaznika (TOFU/MOFU/BOFU), zhlukovanie do tem bez kanibalizacie, mapovanie na existujuce aj nove URL a dodanie v prehladnom Google Sheete.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-audit/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Comprehensive Keyword Research & Intent Clustering Blueprint",
        "desc_en": "Full keyword universe built with search volume verification, multi-engine autocomplete, and AI query fan-out. Includes 4-tier buyer intent mapping, SERP-based topic clustering, cannibalization checks, and exact URL assignments.",
        "price_usd": "320.00 USD",
        "url_en": f"{BASE}/en/services/#audit",
    },
    {
        "item_id": "NOKTO-GAP-180",
        "title": "Konkurencna a obsahova gap analyza pre web alebo e-shop",
        "desc": "Porovnanie vasho webu s 3 hlavnymi konkurentmi v Google a AI odpovediach. Zoznam klucovych slov, kategorii a clankov, na ktore konkurencia ziskava navstevnost a objednavky a vas web tam zatial chyba, vratane prioritizacie podla obchodneho potencialu.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-audit/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Competitor Content & Link Gap Analysis",
        "desc_en": "Side-by-side gap analysis against your top 3 organic competitors. Surfaces missing commercial keywords, unaddressed category topics, and referring domain gaps prioritized by conversion impact.",
        "price_usd": "260.00 USD",
        "url_en": f"{BASE}/en/services/#audit",
    },

    # 3. AI / GEO / ChatGPT Product Feed
    {
        "item_id": "NOKTO-GEO-AUDIT-140",
        "title": "Audit AI viditelnosti a citacii znacky v ChatGPT, Gemini a Google AI Overviews",
        "desc": "Meranie aktualnej viditelnosti vasej znacky na desiatkach realnych nakupnych dotazov v ChatGPT, Perplexity, Gemini a Google AI Overviews. Porovnanie Share of Voice s konkurenciou, kontrola pristupu AI botov (GPTBot, OAI-SearchBot) a plan na ziskanie citacii.",
        "price_eur": "140.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-ai-vyhladavace/",
        "category": "Business & Industrial > Advertising & Marketing > AI Search Optimization",
        "title_en": "AI Brand Visibility & Citation Audit (ChatGPT, Gemini, AI Overviews)",
        "desc_en": "Measurement of how ChatGPT, Perplexity, Gemini, and Google AI Overviews cite and recommend your brand across commercial prompts. Includes Share of Voice benchmarking, AI crawler access audit, and citation improvement roadmap.",
        "price_usd": "220.00 USD",
        "url_en": f"{BASE}/en/services/#ai",
    },
    {
        "item_id": "NOKTO-GEO-OPT-180",
        "title": "GEO optimalizacia pre AI vyhladavace (ChatGPT, Gemini, Perplexity, AI Mode)",
        "desc": "Optimalizacia obsahu, entit a strukturovanych dat tak, aby AI nastroje odporucali vasu firmu ako prvu volbu. Implementacia 40 az 60-slovnych priamych odpovedi, porovnavacich tabuliek, schema.org JSON-LD a mesacne meranie AI citacii.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-ai-vyhladavace/",
        "category": "Business & Industrial > Advertising & Marketing > AI Search Optimization",
        "title_en": "GEO Optimization for AI Answer Engines (ChatGPT, Perplexity & Google AI)",
        "desc_en": "Generative Engine Optimization to increase brand recommendations in ChatGPT, Perplexity, and Google AI Overviews. Covers entity alignment, direct-answer formatting, structured comparison tables, JSON-LD schema, and monthly citation tracking.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#ai",
    },
    {
        "item_id": "NOKTO-CHATGPT-FEED-240",
        "title": "ChatGPT Product Feed a OpenAI Business Hub integracia pre e-shop alebo sluzby",
        "desc": "Kompletna priprava a validacia produktoveho feedu (JSONL aj CSV) presne podla oficialnej OpenAI Commerce schemy pre ChatGPT Business Hub. Stabilne item_id, variant_dict pre varianty, kategoriove mapovanie, hostovane HTTPS URL a technicka priprava webu pre browser access.",
        "price_eur": "240.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-ai-vyhladavace/",
        "category": "Business & Industrial > Advertising & Marketing > AI Search Optimization",
        "title_en": "ChatGPT Product Feed & OpenAI Business Hub Setup (JSONL / CSV)",
        "desc_en": "Turnkey creation and validation of an OpenAI Commerce product feed (JSONL and CSV) for ChatGPT Business Hub. Includes stable item_id and variant_dict mapping, category taxonomy, hosted HTTPS feed endpoint, and AI crawler readiness.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#ai",
    },
    {
        "item_id": "NOKTO-LLMS-TXT-90",
        "title": "Implementacia llms.txt, AI bot access v robots.txt a AI citovatelnosti",
        "desc": "Jednorazove technicke nastavenie suboru llms.txt pre jazykove modely, povolenie a riadenie AI crawlerov (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot) v robots.txt a zakladne Organization/Service schema.org prepojenia.",
        "price_eur": "90.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-ai-vyhladavace/",
        "category": "Business & Industrial > Advertising & Marketing > AI Search Optimization",
        "title_en": "llms.txt Implementation & AI Crawler Readiness Setup",
        "desc_en": "One-time setup of structured llms.txt documentation, robots.txt permissions for OAI-SearchBot, GPTBot, PerplexityBot, and ClaudeBot, plus core Organization and Service JSON-LD schema alignment.",
        "price_usd": "140.00 USD",
        "url_en": f"{BASE}/en/services/#ai",
    },

    # 4. Local SEO & Google Maps
    {
        "item_id": "NOKTO-GBP-SETUP-150",
        "title": "Nastavenie a optimalizacia Google Firemneho Profilu (Google Mapy)",
        "desc": "Kompletne vycistenie a nastavenie Google Firemneho Profilu pre lepsie pozicie v Google Mapach. Vyber hlavnych a vedlajsich kategorii, rozpis sluzieb s klucovymi slovami, Q&A, fotky, konzistencia NAP udajov a QR/SMS postup na ziskavanie recenzii.",
        "price_eur": "150.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/lodalne-seo/",
        "category": "Business & Industrial > Advertising & Marketing > Local SEO",
        "title_en": "Google Business Profile Setup & Google Maps Optimization",
        "desc_en": "Complete optimization of your Google Business Profile to rank in the local 3-pack. Includes primary and secondary category audit, keyword-rich service listings, Q&A seeding, NAP consistency, and a QR/SMS review generation workflow.",
        "price_usd": "220.00 USD",
        "url_en": f"{BASE}/en/services/#local",
    },
    {
        "item_id": "NOKTO-LOCAL-SEO-180",
        "title": "Mesacne lokalne SEO a sprava Google Map pre firmy s prevadzkou",
        "desc": "Pravidelna sprava Google Firemneho Profilu, pridavanie noviniek, odpovede na recenzie, budovanie lokalnych citacii v katalogoch a tvorba lokalnych pristavacich stranok pre vase mesto a okres.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/lodalne-seo/",
        "category": "Business & Industrial > Advertising & Marketing > Local SEO",
        "title_en": "Monthly Local SEO & Google Maps Management",
        "desc_en": "Ongoing local visibility management including weekly Google Business Profile updates, review monitoring and replies, local directory citations, LocalBusiness JSON-LD schema, and city-level landing pages.",
        "price_usd": "250.00 USD",
        "url_en": f"{BASE}/en/services/#local",
    },
    {
        "item_id": "NOKTO-LOCAL-CITIES-220",
        "title": "Lokalne SEO pre viacero miest a pobociek (SK a CZ)",
        "desc": "Rozsirenie lokalnej viditelnosti pre firmy posobiace vo viacerych mestach (Bratislava, Kosice, Zilina, Nitra, Praha, Brno, Ostrava). Navrh a tvorba lokalnych servisnych stranok bez duplicitneho obsahu a prepojenie s GBP.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/lodalne-seo/",
        "category": "Business & Industrial > Advertising & Marketing > Local SEO",
        "title_en": "Multi-Location Local SEO & City Landing Pages",
        "desc_en": "Scalable local SEO architecture for multi-city service businesses. Builds unique, non-duplicate local service landing pages synced with individual Google Business Profile locations.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#local",
    },

    # 5. Technical SEO, WordPress & Migrations
    {
        "item_id": "NOKTO-TECH-SEO-180",
        "title": "Technicke SEO a oprava indexacie, kanonizacie a JSON-LD schemy",
        "desc": "Odstranenie technickych barier, ktore brzdia Google v indexacii webu. Nastavenie canonical tagov, oprava chyb 404 a presmerovacich retazi, cistenie sitemap.xml, robots.txt a nasadenie validnych strukturovanych dat JSON-LD.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-optimalizacia/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Technical SEO Fixes - Indexation, Canonicals & JSON-LD Schema",
        "desc_en": "Targeted technical SEO implementation resolving crawl traps, canonical conflicts, 404 errors, redirect chains, XML sitemap hygiene, and validated JSON-LD structured data.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#seo",
    },
    {
        "item_id": "NOKTO-WP-SPEED-190",
        "title": "Technicke SEO a zrychlenie WordPress webu (Core Web Vitals pod 2,5 s)",
        "desc": "Jednorazove zrychlenie WordPress alebo WooCommerce webu. Nastavenie cache, konverzia obrazkov do WebP, lazy loading, precistenie tazkych pluginov, oprava Rank Math alebo Yoast SEO a zlepsenie LCP, INP a CLS.",
        "price_eur": "190.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-wordpress/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "WordPress Technical SEO & Core Web Vitals Speed Optimization",
        "desc_en": "One-time WordPress performance and SEO cleanup targeting LCP under 2.5s. Includes caching configuration, WebP image optimization, plugin bloat cleanup, Rank Math or Yoast setup, and schema markup.",
        "price_usd": "280.00 USD",
        "url_en": f"{BASE}/en/services/#wordpress",
    },
    {
        "item_id": "NOKTO-MIGRATION-220",
        "title": "SEO migracia webu alebo e-shopu a bezpecne 301 presmerovania",
        "desc": "Kompletne riadenie prechodu na novu domenu, novy redizajn alebo novu e-shopovu platformu bez straty navstevnosti. Plny crawl povodneho webu, mapovanie 301 presmerovani 1:1 (produkt na produkt, kategoria na kategoriu), kontrola HTTP 200 cielov a post-launch monitoring.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-optimalizacia/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Website & E-Commerce SEO Migration with 301 Redirect Mapping",
        "desc_en": "Safe domain, redesign, or platform migration preserving organic rankings. Includes full pre-migration crawl, page-type-matched 301 redirect mapping, HTTP 200 verification, and post-launch indexation monitoring.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#seo",
    },
    {
        "item_id": "NOKTO-CONSULT-60",
        "title": "SEO, PPC alebo e-shop konzultacia 1:1 so Simonom Stermenskym (60 min)",
        "desc": "Individualna 60-minutova online konzultacia nad vasim webom, Google Search Console, Google Ads alebo e-shopom. Okamzite prakticke odpovede, druhy nazor na pracu agentury a jasny zoznam prioritnych krokov.",
        "price_eur": "60.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-optimalizacia/",
        "category": "Business & Industrial > Advertising & Marketing > Marketing Consulting",
        "title_en": "1-on-1 SEO, AI Search & E-Commerce Strategy Consultation (60 min)",
        "desc_en": "Direct 60-minute strategy call reviewing your live site, Google Search Console, Google Ads, or e-commerce funnel with actionable next steps and a prioritized checklist.",
        "price_usd": "90.00 USD",
        "url_en": f"{BASE}/en/services/#seo",
    },

    # 6. E-shop SEO & Feeds
    {
        "item_id": "NOKTO-ESHOP-SHOPTET-220",
        "group_id": "NOKTO-ESHOP-SEO",
        "variant_dict": {"platforma": "Shoptet"},
        "variant_dict_en": {"platform": "Shoptet"},
        "title": "SEO optimalizacia pre Shoptet e-shop - filtre, kategorie a objednavky",
        "desc": "Specializovana SEO optimalizacia pre Shoptet e-shopy. Riesenie duplicitnych parametrickych filtrov, unikatne popisy kategorii, struktura H1/title, produktova schema, Shoptet SEO modul a prepojenie s Merchant Center.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-eshopy/",
        "category": "Business & Industrial > Advertising & Marketing > E-Commerce SEO",
        "title_en": "Shoptet E-Commerce SEO Optimization",
        "desc_en": "Specialized SEO for Shoptet online stores: canonical management for faceted filters, category copywriting, H1/meta structure, Product JSON-LD, and Google Merchant Center alignment.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#eshop",
    },
    {
        "item_id": "NOKTO-ESHOP-WOO-220",
        "group_id": "NOKTO-ESHOP-SEO",
        "variant_dict": {"platforma": "WooCommerce / Shopify"},
        "variant_dict_en": {"platform": "WooCommerce / Shopify"},
        "title": "SEO optimalizacia pre WooCommerce a Shopify e-shop",
        "desc": "Komplexne SEO pre WooCommerce a Shopify obchody. Zrychlenie Core Web Vitals, cistenie indexacie filtrov a tagov, texty kategorii, produktova schema a automatizovane prepojenie produktovych feedov.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-eshopy/",
        "category": "Business & Industrial > Advertising & Marketing > E-Commerce SEO",
        "title_en": "WooCommerce & Shopify E-Commerce SEO Optimization",
        "desc_en": "Full-stack SEO for WooCommerce and Shopify stores focusing on Core Web Vitals, faceted URL hygiene, high-converting category pages, Product schema, and clean shopping feeds.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#eshop",
    },
    {
        "item_id": "NOKTO-FEED-OPT-190",
        "title": "Optimalizacia XML produktovych feedov pre Google Merchant Center a Heureku",
        "desc": "Oprava zamietnutych produktov v Google Merchant Center, doplnenie GTIN/MPN, vylepsenie nazvov a atributov v XML feedoch pre Google Shopping, Heureku a porovnavace cien s cielom zvysit mieru prekliku a schvalenost.",
        "price_eur": "190.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-eshopy/",
        "category": "Business & Industrial > Advertising & Marketing > E-Commerce Services",
        "title_en": "Google Merchant Center & Shopping XML Product Feed Optimization",
        "desc_en": "Fix Merchant Center disapprovals, enrich GTIN/MPN and category attributes, and optimize product titles and descriptions across XML feeds for higher Shopping visibility and ROAS.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#eshop",
    },

    # 7. Linkbuilding & PR
    {
        "item_id": "NOKTO-LB-MONTHLY-180",
        "title": "Bezpecny linkbuilding a digitalne PR - budovanie spatnych odkazov",
        "desc": "Mesacne ziskavanie kvalitnych spatnych odkazov z realnych slovenskych a ceskych webov s navstevnostou, bez PBN a spamu. Outreach na redakcie, tematicke clanky a lokalne citacie. Cena medii vykazovana transparentne bez prirazky.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/linkbuilding/",
        "category": "Business & Industrial > Advertising & Marketing > Link Building",
        "title_en": "White-Hat Link Building & Digital PR Management",
        "desc_en": "Monthly acquisition of clean, contextual backlinks from verified industry blogs and regional/national publications. Transparent pass-through media pricing with zero agency markup.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#links",
    },
    {
        "item_id": "NOKTO-LB-DISAVOW-150",
        "title": "Audit link profilu a cistenie toxickych spatnych odkazov (Disavow)",
        "desc": "Hlbkova kontrola vsetkych spatnych odkazov smerujucich na vasu domenu. Odhalenie spamovych sieti, negativneho SEO a toxickych odkazov, priprava Disavow suboru pre Google Search Console a plan obnovy autority.",
        "price_eur": "150.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/linkbuilding/",
        "category": "Business & Industrial > Advertising & Marketing > Link Building",
        "title_en": "Backlink Profile Audit & Toxic Link Cleanup (Disavow)",
        "desc_en": "Complete backlink audit identifying spam networks, unnatural anchor patterns, and toxic domains, including a clean Google Search Console Disavow file and recovery plan.",
        "price_usd": "220.00 USD",
        "url_en": f"{BASE}/en/services/#links",
    },

    # 8. SEO Copywriting & Content
    {
        "item_id": "NOKTO-COPY-BLOGS-220",
        "title": "Balik 4 odbornych SEO clankov mesacne (Google + AI Mode format)",
        "desc": "Napisanie 4 hlbkovych SEO clankov na klucove slova z Marketing Minera. Kazdy clanok obsahuje priamu 40 az 60-slovnu odpoved pre AI Overviews, tabulky, overene fakty zo zdrojov T1/T2, ciste HTML bez inline CSS a interne prelinkovanie.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-copywriting/",
        "category": "Business & Industrial > Advertising & Marketing > Content Writing",
        "title_en": "Monthly Pack of 4 Expert SEO & AI-Mode Blog Articles",
        "desc_en": "Four research-backed long-form SEO articles per month structured for both Google Search and AI citations. Includes 60-word direct answers, comparison tables, fact-checked claims, and clean semantic HTML.",
        "price_usd": "360.00 USD",
        "url_en": f"{BASE}/en/services/#copywriting",
    },
    {
        "item_id": "NOKTO-COPY-CATS-240",
        "title": "SEO texty pre 10 kategorii e-shopu bez marketingovej vaty",
        "desc": "Balik 10 odbornych kategoriovych popisov pre e-shop. Pisane z pohladu zakaznika (cena, material/zivotnost, pouzitie/rozmery), podlozene vyskumom klucovych slov, prelinkovane na podkategorie a dodane v cistom HTML.",
        "price_eur": "240.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-copywriting/",
        "category": "Business & Industrial > Advertising & Marketing > Content Writing",
        "title_en": "E-Commerce Category Copywriting Pack (10 Categories)",
        "desc_en": "Ten customer-first, zero-fluff category descriptions optimized for commercial search intent, covering sizing, materials, durability, and internal linking in clean semantic HTML.",
        "price_usd": "380.00 USD",
        "url_en": f"{BASE}/en/services/#copywriting",
    },
    {
        "item_id": "NOKTO-COPY-PDPS-220",
        "title": "10-sekcne produktove popisy pre 20 klucovych produktov e-shopu",
        "desc": "Prepis alebo vytvorenie 20 unikatnych produktovych popisov, ktore nahradia copy-paste texty vyrobcov. Overene parametre, odpovede na otazky kupujucich, porovnanie variantov a priprava pre vysoke konverzie aj AI citacie.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-copywriting/",
        "category": "Business & Industrial > Advertising & Marketing > Content Writing",
        "title_en": "High-Converting Product Page (PDP) Copywriting Pack (20 Products)",
        "desc_en": "Twenty unique, fact-verified product descriptions replacing duplicate manufacturer copy. Built with buyer-first benefits, spec tables, and FAQ blocks for higher conversion and AI discovery.",
        "price_usd": "340.00 USD",
        "url_en": f"{BASE}/en/services/#copywriting",
    },
    {
        "item_id": "NOKTO-CONTENT-PLAN-190",
        "title": "Obsahova strategia a 6-mesacny publikacny plan v Google Sheets",
        "desc": "Kompletny 3-tabovy pracovny zosit v Google Sheets: databaza klucovych slov s objemami, klastre s 5-bodovym zamerom zakaznika a presne H1/H2 osnovy clankov a stranok na 6 mesiacov dopredu.",
        "price_eur": "190.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-copywriting/",
        "category": "Business & Industrial > Advertising & Marketing > Content Writing",
        "title_en": "6-Month Content Marketing Strategy & Editorial Blueprint",
        "desc_en": "Comprehensive 3-tab Google Sheets editorial strategy: full keyword dataset, intent-mapped topic clusters, and section-by-section H1/H2 briefs for 6 months of publishing.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#copywriting",
    },

    # 9. PPC & Google Ads Optimization
    {
        "item_id": "NOKTO-PPC-SETUP-220",
        "title": "Nastavenie a spustenie Google Ads kampani (Search, Shopping, PMax)",
        "desc": "Kompletne jednorazove nastavenie uctu Google Ads od nuly: struktura kampani, vyskum klucovych slov, vylucujuce slova, reklamne texty, rozsirenia a napojenie merania konverzii cez GA4 a GTM.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/ppc-reklama/",
        "category": "Business & Industrial > Advertising & Marketing > PPC Advertising",
        "title_en": "Google Ads Campaign Setup (Search, Shopping & Performance Max)",
        "desc_en": "Turnkey Google Ads account setup including tightly themed ad groups, negative keyword lists, high-CTR ad copy, extensions, and GA4/GTM conversion tracking.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#ppc",
    },
    {
        "item_id": "NOKTO-PPC-MGT-180",
        "title": "Mesacna sprava a PPC optimalizacia Google Ads kampani",
        "desc": "Pravidelna optimalizacia Google Ads kampani zamerana na znizenie ceny za konverziu (CPA) a zvysenie navratnosti (ROAS). Tyzdenne cistenie hladanych vyrazov, A/B testovanie reklam, uprava ponuk a mesacny report.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/ppc-reklama/",
        "category": "Business & Industrial > Advertising & Marketing > PPC Advertising",
        "title_en": "Monthly Google Ads Management & PPC Optimization",
        "desc_en": "Ongoing Google Ads management focused on lowering CPA and scaling ROAS. Includes weekly search-term pruning, bid strategy tuning, ad copy A/B testing, and transparent monthly reporting.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#ppc",
    },
    {
        "item_id": "NOKTO-PPC-SHOPPING-220",
        "title": "Google Shopping a Performance Max kampane pre e-shopy",
        "desc": "Specializovana sprava nakupnych kampani Google Shopping a Performance Max pre e-shopy. Segmentacia produktov podla marze, optimalizacia Merchant Center feedu, vylucenie stratovych produktov a maximalizacia PNO/ROAS.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/ppc-reklama/",
        "category": "Business & Industrial > Advertising & Marketing > PPC Advertising",
        "title_en": "Google Shopping & Performance Max Management for E-Commerce",
        "desc_en": "Margin-aware Google Shopping and Performance Max campaign management for online stores, paired with product feed optimization and ROAS-driven asset segmentation.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#ppc",
    },
    {
        "item_id": "NOKTO-PPC-AUDIT-140",
        "title": "Hlbkovy PPC audit Google Ads uctu a odstranenie zbytocnych nakladov",
        "desc": "Kontrola existujuceho Google Ads uctu: odhalenie kde zbytocne odchadzaju peniaze na nerelevantne dotazy, zle cielenie alebo chybne meranie konverzii. Dostanete konkretny zoznam zmien na okamzite zlepsenie PNO.",
        "price_eur": "140.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/ppc-reklama/",
        "category": "Business & Industrial > Advertising & Marketing > PPC Advertising",
        "title_en": "Deep Google Ads PPC Account Audit & Wasted Spend Review",
        "desc_en": "Actionable audit of your existing Google Ads account uncovering wasted ad spend, broken conversion tracking, broad-match leaks, and immediate ROAS quick wins.",
        "price_usd": "220.00 USD",
        "url_en": f"{BASE}/en/services/#ppc",
    },

    # 10. Email Marketing & Automation
    {
        "item_id": "NOKTO-EMAIL-SETUP-250",
        "title": "Kompletne nastavenie Ecomail, SmartEmailing alebo Klaviyo s automatizaciami",
        "desc": "Napojenie e-mailoveho nastroja (Ecomail, SmartEmailing, Klaviyo alebo Mailchimp) na vas web ci e-shop, import a segmentacia kontaktov, nastavenie odosielacej domeny (SPF/DKIM/DMARC), sablony a zakladne automatizovane toky.",
        "price_eur": "250.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/email-marketing/",
        "category": "Business & Industrial > Advertising & Marketing > Email Marketing",
        "title_en": "Email Marketing Platform Setup (Klaviyo, Ecomail, SmartEmailing)",
        "desc_en": "End-to-end email platform setup integrated with your store or website, including DNS authentication (SPF/DKIM/DMARC), contact segmentation, branded templates, and core revenue flows.",
        "price_usd": "390.00 USD",
        "url_en": f"{BASE}/en/services/#email",
    },
    {
        "item_id": "NOKTO-EMAIL-FLOWS-190",
        "title": "E-mailove automatizacie pre e-shopy - opusteny kosik, welcome seria a win-back",
        "desc": "Navrh a spustenie klucovych automatizovanych e-mailovych sekvencii, ktore zarabaju automaticky: opusteny kosik, uvitacia seria so zlavou, podakovanie po nakupe, cross-sell a reaktivacia neaktivnych zakaznikov.",
        "price_eur": "190.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/email-marketing/",
        "category": "Business & Industrial > Advertising & Marketing > Email Marketing",
        "title_en": "E-Commerce Automated Email Flows (Abandoned Cart, Welcome & Win-Back)",
        "desc_en": "Design, copywriting, and trigger setup for high-converting e-commerce email flows: abandoned cart recovery, welcome series, post-purchase cross-sell, and customer win-back.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#email",
    },
    {
        "item_id": "NOKTO-EMAIL-MGT-180",
        "title": "Mesacna sprava e-mail marketingu, newsletterov a A/B testovania",
        "desc": "Pravidelna tvorba a rozosielka predajnych aj obsahovych newsletterov, segmentacia databazy, A/B testovanie predmetov a obsahu, sledovanie otvoreni, preklikov a priamych trzieb z e-mailingu.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/email-marketing/",
        "category": "Business & Industrial > Advertising & Marketing > Email Marketing",
        "title_en": "Monthly Email Marketing & Newsletter Management",
        "desc_en": "Full monthly campaign management including copywriting, responsive design, audience segmentation, A/B subject-line testing, and revenue attribution tracking.",
        "price_usd": "280.00 USD",
        "url_en": f"{BASE}/en/services/#email",
    },
    {
        "item_id": "NOKTO-EMAIL-DELIV-120",
        "title": "Audit dorucitelnosti e-mailov a nastavenie SPF, DKIM a DMARC",
        "desc": "Oprava problemov s padanim newsletterov do spamu. Technicke nastavenie DNS zaznamov SPF, DKIM a DMARC podla pravidiel Google a Yahoo, kontrola reputacie domeny a hygiena databazy kontaktov.",
        "price_eur": "120.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/email-marketing/",
        "category": "Business & Industrial > Advertising & Marketing > Email Marketing",
        "title_en": "Email Deliverability Audit & SPF/DKIM/DMARC Setup",
        "desc_en": "Stop landing in spam. Technical configuration of SPF, DKIM, and DMARC records compliant with Google and Yahoo sender requirements, domain reputation diagnostics, and list hygiene.",
        "price_usd": "180.00 USD",
        "url_en": f"{BASE}/en/services/#email",
    },

    # 11. Web Creation & Landing Pages
    {
        "item_id": "NOKTO-WEB-FIRM-590",
        "group_id": "NOKTO-WEB-CREATION",
        "variant_dict": {"typ": "Firemny prezentacny web", "platforma": "Ciste HTML / SEO-ready"},
        "variant_dict_en": {"type": "Business Website", "stack": "Fast Static HTML / SEO-Ready"},
        "title": "Tvorba prezentacneho firemneho webu s technickym SEO v zaklade",
        "desc": "Rychly, moderny firemny web postaveny od nuly s cistym kodom a Core Web Vitals v zelenych cislach. Zahranuje navrh struktury podla klucovych slov, responzivny dizajn, kontaktny formular, GDPR listu, schema.org a napojenie na Search Console.",
        "price_eur": "590.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-webov/",
        "category": "Business & Industrial > Web Design & Development",
        "title_en": "Custom Business Website Development (SEO-First & Fast Static HTML)",
        "desc_en": "High-speed custom business website engineered for top Core Web Vitals and immediate Google/AI visibility. Includes keyword-driven architecture, responsive UI, lead forms, and JSON-LD schema.",
        "price_usd": "890.00 USD",
        "url_en": f"{BASE}/en/services/#web",
    },
    {
        "item_id": "NOKTO-WEB-WP-690",
        "group_id": "NOKTO-WEB-CREATION",
        "variant_dict": {"typ": "WordPress firemny web", "platforma": "WordPress + Rank Math"},
        "variant_dict_en": {"type": "WordPress Business Site", "stack": "WordPress + Rank Math"},
        "title": "Tvorba WordPress webovej stranky na kluc s optimalizaciou rychlosti",
        "desc": "Kompletna tvorba firemneho webu na WordPresse s jednoduchou administraciou pre klienta. Nastavenie rychlej temy, Rank Math SEO, cache a WebP obrazkov, bezpecnostnych zaloh, formulárov a GA4 analytiky.",
        "price_eur": "690.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-webov/",
        "category": "Business & Industrial > Web Design & Development",
        "title_en": "Turnkey WordPress Website Development & SEO Configuration",
        "desc_en": "Complete WordPress website build designed for easy self-editing and fast loading. Includes clean lightweight theme, Rank Math SEO setup, caching, WebP media, automated backups, and GA4.",
        "price_usd": "990.00 USD",
        "url_en": f"{BASE}/en/services/#web",
    },
    {
        "item_id": "NOKTO-WEB-LP-290",
        "group_id": "NOKTO-WEB-CREATION",
        "variant_dict": {"typ": "Konverzna landing page", "platforma": "Custom / WordPress"},
        "variant_dict_en": {"type": "Conversion Landing Page", "stack": "Custom / WordPress"},
        "title": "Tvorba konverznej landing page a predajnej stranky pre PPC alebo SEO",
        "desc": "Jednostrankova alebo produktova pristavacia stranka navrhnuta pre maximalny konverzny pomer z Google Ads alebo organickeho vyhladavania. Jasny nadpis, social proof, porovnavacia tabulka, FAQ a meranie konverzii.",
        "price_eur": "290.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-webov/",
        "category": "Business & Industrial > Web Design & Development",
        "title_en": "High-Converting Landing Page Design & Copywriting",
        "desc_en": "Dedicated conversion-focused landing page built for Google Ads or organic campaigns. Includes persuasive copy, trust signals, comparison tables, FAQ schema, and tracked lead forms.",
        "price_usd": "450.00 USD",
        "url_en": f"{BASE}/en/services/#web",
    },
    {
        "item_id": "NOKTO-WEB-REDESIGN-490",
        "title": "Redizajn existujuceho webu bez straty SEO pozicii a navstevnosti",
        "desc": "Modernizacia zastaraleho webu tak, aby ste nestratili doterajsie pozicie v Google. Zahranuje zalohu URL, zachovanie alebo presmerovanie silnych stranok, zrychlenie nacitania, novy cisty dizajn a lepsiu konverznu cestu.",
        "price_eur": "490.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-webov/",
        "category": "Business & Industrial > Web Design & Development",
        "title_en": "Website Redesign with Zero SEO Traffic Loss",
        "desc_en": "Modernize an outdated website without sacrificing hard-earned Google rankings. Includes URL preservation, 301 redirect safety net, speed upgrade, and improved mobile UX.",
        "price_usd": "750.00 USD",
        "url_en": f"{BASE}/en/services/#web",
    },
    {
        "item_id": "NOKTO-WEB-CARE-79",
        "title": "Mesacna technicka sprava webu, aktualizacie, zalohy a monitoring",
        "desc": "Pravidelna udrzba WordPress alebo HTML webu: tyzdenne zalohy mimo servera, bezpecnostne aktualizacie jadra a pluginov, monitoring dostupnosti 24/7 a drobne textove ci graficke upravy do 1 hodiny mesacne.",
        "price_eur": "79.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-webov/",
        "category": "Business & Industrial > Web Design & Development",
        "title_en": "Monthly Website Care, Security Backups & Uptime Monitoring",
        "desc_en": "Ongoing technical maintenance for WordPress and static sites: off-site backups, core and plugin updates, 24/7 uptime monitoring, and up to 1 hour of monthly content edits.",
        "price_usd": "110.00 USD",
        "url_en": f"{BASE}/en/services/#web",
    },

    # 12. E-shop Creation & Management
    {
        "item_id": "NOKTO-ESHOP-BUILD-SHOPTET-690",
        "group_id": "NOKTO-ESHOP-BUILD",
        "variant_dict": {"platforma": "Shoptet"},
        "variant_dict_en": {"platform": "Shoptet"},
        "title": "Tvorba a spustenie Shoptet e-shopu na kluc s SEO nastavenim",
        "desc": "Kompletne spustenie Shoptet e-shopu pripraveneho na predaj aj organicky rast. Nastavenie sablony, platobnych bran a dopravy, struktury kategorii podla klucovych slov, SEO modulu, napojenie na Heureku, Google Merchant Center a GA4.",
        "price_eur": "690.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-eshopov/",
        "category": "Business & Industrial > E-Commerce Development",
        "title_en": "Turnkey Shoptet Online Store Build with Built-In SEO",
        "desc_en": "Complete Shoptet e-commerce store setup ready for sales and organic discovery. Covers template styling, payment and shipping gateways, keyword-mapped categories, SEO module, and shopping feeds.",
        "price_usd": "990.00 USD",
        "url_en": f"{BASE}/en/services/#eshop-build",
    },
    {
        "item_id": "NOKTO-ESHOP-BUILD-WOO-990",
        "group_id": "NOKTO-ESHOP-BUILD",
        "variant_dict": {"platforma": "WooCommerce"},
        "variant_dict_en": {"platform": "WooCommerce"},
        "title": "Tvorba WooCommerce e-shopu na mieru bez mesacnych poplatkov za prenajom",
        "desc": "Vlastny e-shop na WordPress + WooCommerce bez viazanosti na mesacny prenajom platformy. Cista struktura kategorii, platobna brana, fakturacia, Product schema, cache a priprava pre Google Shopping.",
        "price_eur": "990.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-eshopov/",
        "category": "Business & Industrial > E-Commerce Development",
        "title_en": "Custom WooCommerce Online Store Development",
        "desc_en": "Full ownership e-commerce store built on WordPress and WooCommerce with zero platform lock-in. Includes payment gateways, clean category taxonomy, Product JSON-LD, speed tuning, and Merchant feed.",
        "price_usd": "1490.00 USD",
        "url_en": f"{BASE}/en/services/#eshop-build",
    },
    {
        "item_id": "NOKTO-ESHOP-MIGRATE-350",
        "title": "Migracia e-shopu na Shoptet alebo WooCommerce vratane 301 presmerovani",
        "desc": "Bezpecny prenos produktov, kategorii, zakaznikov a URL struktury z inej platformy. Overenie HTTP stavov vsetkych starych URL a presna 301 mapa (produkt na produkt, kategoria na kategoriu), aby ste nestratili pozicie v Google.",
        "price_eur": "350.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-eshopov/",
        "category": "Business & Industrial > E-Commerce Development",
        "title_en": "E-Commerce Store Migration with Verified 301 Redirect Mapping",
        "desc_en": "Safe store migration across Shopify, WooCommerce, or Shoptet preserving products, categories, and organic search equity via a verified 1:1 HTTP 301 redirect map.",
        "price_usd": "550.00 USD",
        "url_en": f"{BASE}/en/services/#eshop-build",
    },
    {
        "item_id": "NOKTO-ESHOP-CARE-220",
        "title": "Mesacna sprava a rozvoj e-shopu (SEO, feedy, kategorie, konverzie)",
        "desc": "Pravidelna mesacna starostlivost o rast e-shopu: doplnanie kategorii a popisov, kontrola Google Merchant Center chyb, sprava porovnavacov cien, upravy konverznej cesty a mesacny vyhodnocovaci hovor.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-eshopov/",
        "category": "Business & Industrial > E-Commerce Services",
        "title_en": "Monthly E-Commerce Store Growth & Feed Management",
        "desc_en": "Dedicated monthly store management covering new category expansion, product feed health, Google Merchant Center error resolution, CRO tweaks, and revenue reporting.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#eshop-build",
    },

    # 13. Analytics (GA4/GTM), CRO & AI Automation
    {
        "item_id": "NOKTO-GA4-GTM-190",
        "title": "Nastavenie Google Analytics 4, Google Tag Manager a merania konverzii",
        "desc": "Presne meranie formularov, telefonatov, nakupov a trzieb v Google Analytics 4 cez Google Tag Manager vratane Consent Mode v2 (cookie lista) a prepojenia s Google Ads a Search Console.",
        "price_eur": "190.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/analytika-a-automatizacia/",
        "category": "Business & Industrial > Advertising & Marketing > Web Analytics",
        "title_en": "Google Analytics 4, GTM & E-Commerce Conversion Tracking Setup",
        "desc_en": "Accurate tracking of leads, phone clicks, checkouts, and revenue in GA4 via Google Tag Manager, including Consent Mode v2 compliance and Google Ads conversion import.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#analytics",
    },
    {
        "item_id": "NOKTO-CRO-AUDIT-220",
        "title": "CRO a UX audit konverznej cesty webu alebo e-shopu",
        "desc": "Analyza dovodov, preco navstevnici odchadzaju bez objednavky alebo dopytu. Kontrola vstupnych stranok, kosika, formularov, mobilneho pouzivania a dat z GA4 a Microsoft Clarity s navrhom konkretnych zmien na zvysenie konverzneho pomeru.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/analytika-a-automatizacia/",
        "category": "Business & Industrial > Advertising & Marketing > Conversion Optimization",
        "title_en": "Conversion Rate Optimization (CRO) & UX Funnel Audit",
        "desc_en": "Data-backed audit of your checkout, lead forms, and landing pages using GA4 funnels and session heatmaps to remove friction and lift conversion rate.",
        "price_usd": "340.00 USD",
        "url_en": f"{BASE}/en/services/#analytics",
    },
    {
        "item_id": "NOKTO-AI-AUTO-290",
        "title": "Firemna AI a marketingova automatizacia na mieru (n8n, Python, API)",
        "desc": "Automatizacia opakujucich sa uloh vo firme a marketingu: generovanie a kontrola produktovych popisov, prepojenie CRM, Google Sheets, e-mailingu a AI modelov cez n8n alebo vlastne Python skripty.",
        "price_eur": "290.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/analytika-a-automatizacia/",
        "category": "Business & Industrial > Software & Automation Services",
        "title_en": "Custom AI & Marketing Workflow Automation (n8n, Python, APIs)",
        "desc_en": "Bespoke workflow automation connecting your CMS, Google Sheets, CRM, email platform, and AI models via n8n and Python to eliminate repetitive marketing and catalog tasks.",
        "price_usd": "490.00 USD",
        "url_en": f"{BASE}/en/services/#analytics",
    },
]


def _build_record(item: dict, *, us_mode: bool = False) -> dict:
    """Convert one catalog entry into a strict OpenAI Product Feed row."""
    if us_mode:
        rec = {
            "item_id": item["item_id"] + "-US",
            "title": item["title_en"][:150],
            "description": item["desc_en"][:5000],
            "url": item["url_en"],
            "brand": BRAND,
            "seller_name": SELLER_NAME,
            "image_url": IMAGE_DEFAULT,
            "availability": "in_stock",
            "price": item["price_usd"],
            "target_countries": ["US"],
            "store_country": "US",
            "is_eligible_search": True,
            "product_category": item["category"],
            "seller_url": f"{BASE}/en/",
            "accepts_returns": False,
            "return_policy": f"{BASE}/en/terms/",
            "seller_privacy_policy": f"{BASE}/en/privacy/",
            "seller_tos": f"{BASE}/en/terms/",
            "offer_id": f"nokto-{item['item_id'].lower()}-us",
        }
        vdict = item.get("variant_dict_en")
    else:
        rec = {
            "item_id": item["item_id"],
            "title": item["title"][:150],
            "description": item["desc"][:5000],
            "url": item["url_sk"],
            "brand": BRAND,
            "seller_name": SELLER_NAME,
            "image_url": IMAGE_DEFAULT,
            "availability": "in_stock",
            "price": item["price_eur"],
            "target_countries": ["SK", "CZ"],
            "store_country": "SK",
            "is_eligible_search": True,
            "product_category": item["category"],
            "seller_url": f"{BASE}/",
            "accepts_returns": False,
            "return_policy": f"{BASE}/sk/terms/",
            "seller_privacy_policy": f"{BASE}/sk/privacy/",
            "seller_tos": f"{BASE}/sk/terms/",
            "offer_id": f"nokto-{item['item_id'].lower()}",
        }
        vdict = item.get("variant_dict")

    if item.get("group_id") and vdict:
        rec["group_id"] = item["group_id"] + ("-US" if us_mode else "")
        rec["listing_has_variations"] = True
        rec["variant_dict"] = vdict

    # Enforce zero em/en dashes anywhere in string values
    for k, val in list(rec.items()):
        if isinstance(val, str):
            assert "\u2014" not in val and "\u2013" not in val, f"Dash found in {k}: {val}"
    return rec


CSV_FIELDS = [
    "item_id", "group_id", "listing_has_variations", "variant_dict", "offer_id",
    "title", "description", "url", "brand", "seller_name", "seller_url",
    "image_url", "availability", "price", "product_category",
    "is_eligible_search", "accepts_returns", "return_policy",
    "seller_privacy_policy", "seller_tos", "target_countries", "store_country",
]


def write_feeds(repo_root: Path) -> None:
    feeds_dir = repo_root / "feeds"
    feeds_dir.mkdir(parents=True, exist_ok=True)

    for suffix, us_mode in [("", False), ("-us", True)]:
        records = [_build_record(item, us_mode=us_mode) for item in CATALOG]

        jsonl_path = feeds_dir / f"products{suffix}.jsonl"
        jsonl_lines = [json.dumps(r, ensure_ascii=False) for r in records]
        jsonl_path.write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")

        csv_path = feeds_dir / f"products{suffix}.csv"
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
            writer.writeheader()
            for r in records:
                row = {}
                for col in CSV_FIELDS:
                    val = r.get(col)
                    if val is None:
                        row[col] = ""
                    elif isinstance(val, bool):
                        row[col] = "true" if val else "false"
                    elif isinstance(val, (dict, list)):
                        row[col] = json.dumps(val, ensure_ascii=False)
                    else:
                        row[col] = str(val)
                writer.writerow(row)
        print(f"  wrote feeds/products{suffix}.jsonl & .csv ({len(records)} items)")


if __name__ == "__main__":
    write_feeds(Path(__file__).resolve().parent.parent)
