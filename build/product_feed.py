# -*- coding: utf-8 -*-
"""
OpenAI / ChatGPT Product Feed generator for Nokto Studio.

Follows the OpenAI Commerce Product Feed Schema:
https://developers.openai.com/commerce/specs/file-upload/products

Generates:
  - feeds/products.jsonl      (SK primary catalog in EUR)
  - feeds/products.csv        (SK CSV version)
  - feeds/products-cz.jsonl   (CZ catalog in EUR)
  - feeds/products-cz.csv     (CZ CSV version)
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

CATALOG: list[dict] = [
    # 1. SEO Retainers (3 variants in one group)
    {
        "item_id": "NOKTO-SEO-RET-180",
        "group_id": "NOKTO-SEO-RETAINER",
        "variant_dict": {"balicek": "Základ (180 EUR/mes)", "trh": "SK"},
        "variant_dict_cz": {"balicek": "Základ (180 EUR/měs)", "trh": "CZ"},
        "variant_dict_en": {"tier": "Starter (250 USD/mo)", "market": "US/Global"},
        "title": "SEO a GEO mesačný retainer Základ: technické SEO, Google Mapy a ChatGPT viditeľnosť",
        "desc": "Mesačný SEO retainer bez viazanosti pre menší firemný web alebo začínajúci e-shop. Zahŕňa technickú optimalizáciu, on-page SEO, nastavenie Google Firemného Profilu, GEO optimalizáciu pre ChatGPT a meranie citácií v Google AI Overviews. Vstupný audit webu je zdarma.",
        "title_cz": "SEO a GEO měsíční retainer Základ: technické SEO, Google Mapy a ChatGPT viditelnost",
        "desc_cz": "Měsíční SEO retainer bez závazků pro menší firemní web nebo začínající e-shop. Zahrnuje technickou optimalizaci, on-page SEO, nastavení Firemního profilu Google, GEO optimalizaci pro ChatGPT a měření citací v Google AI Overviews. Vstupní audit webu je zdarma.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/cennik/",
        "url_cz": f"{BASE}/cz/cenik/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Monthly SEO & GEO Retainer Starter: Technical SEO, Maps & ChatGPT Visibility",
        "desc_en": "No-lock-in monthly SEO retainer for small business websites. Includes technical SEO fixes, on-page optimization, Google Business Profile maintenance, GEO visibility in ChatGPT, AI Overviews citation tracking, and a monthly 30-minute reporting call.",
        "price_usd": "250.00 USD",
        "url_en": f"{BASE}/en/pricing/",
    },
    {
        "item_id": "NOKTO-SEO-RET-220",
        "group_id": "NOKTO-SEO-RETAINER",
        "variant_dict": {"balicek": "Rast (220 EUR/mes)", "trh": "SK"},
        "variant_dict_cz": {"balicek": "Růst (220 EUR/měs)", "trh": "CZ"},
        "variant_dict_en": {"tier": "Growth (450 USD/mo)", "market": "US/Global"},
        "title": "SEO a GEO mesačný retainer Rast: obsahové stránky, linkbuilding a AI odporúčania",
        "desc": "Najčastejšia voľba pre rastúce firmy a e-shopy. Obsahuje všetko z balíčka Základ plus tvorbu nových obsahových stránok podľa prieskumu kľúčových slov, interné prelinkovanie, linkbuilding, analýzu konkurencie a podrobné meranie citácií v ChatGPT a Google AI.",
        "title_cz": "SEO a GEO měsíční retainer Růst: obsahové stránky, linkbuilding a AI doporučení",
        "desc_cz": "Nejčastější volba pro rostoucí firmy a e-shopy. Obsahuje vše z balíčku Základ plus tvorbu nových obsahových stránek podle průzkumu klíčových slov, interní prolinkování, linkbuilding, analýzu konkurence a podrobné měření citací v ChatGPT a Google AI.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/cennik/",
        "url_cz": f"{BASE}/cz/cenik/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Monthly SEO & GEO Retainer Growth: Content Expansion, Link Building & AI Search",
        "desc_en": "Most popular monthly retainer for growing companies and e-commerce stores. Includes everything in Starter plus high-intent content creation, internal linking architecture, backlink outreach, competitor gap tracking, and ChatGPT citation optimization.",
        "price_usd": "450.00 USD",
        "url_en": f"{BASE}/en/pricing/",
    },
    {
        "item_id": "NOKTO-SEO-RET-290",
        "group_id": "NOKTO-SEO-RETAINER",
        "variant_dict": {"balicek": "Autorita (290 EUR/mes)", "trh": "SK"},
        "variant_dict_cz": {"balicek": "Autorita (290 EUR/měs)", "trh": "CZ"},
        "variant_dict_en": {"tier": "Authority (750 USD/mo)", "market": "US/Global"},
        "title": "SEO a GEO mesačný retainer Autorita: expanzia tém, PR a prioritný servis",
        "desc": "Komplexný mesačný retainer pre konkurenčné odvetvia a väčšie e-shopy. Systematická expanzia tematických klastrov, budovanie entít a autority v ChatGPT a Gemini, aktívny linkbuilding z overených médií, pokročilý AI reporting a 60-minútová mesačná konzultácia.",
        "title_cz": "SEO a GEO měsíční retainer Autorita: expanze témat, PR a prioritní servis",
        "desc_cz": "Komplexní měsíční retainer pro konkurenční obory a větší e-shopy. Systematická expanze tematických clusterů, budování entit a autority v ChatGPT a Gemini, aktivní linkbuilding z ověřených médií, pokročilý AI reporting a 60minutová měsíční konzultace.",
        "price_eur": "290.00 EUR",
        "url_sk": f"{BASE}/sk/cennik/",
        "url_cz": f"{BASE}/cz/cenik/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Monthly SEO & GEO Retainer Authority: Full Topical Expansion, Digital PR & Priority",
        "desc_en": "Full-scale SEO and GEO retainer for competitive industries and e-commerce brands. Covers custom topical cluster expansion, entity authority building for ChatGPT and Gemini, digital PR link building, advanced AI visibility analytics, and 60-minute strategy calls.",
        "price_usd": "750.00 USD",
        "url_en": f"{BASE}/en/pricing/",
    },

    # 2. SEO Audits & Keyword Research
    {
        "item_id": "NOKTO-AUDIT-WEB-180",
        "group_id": "NOKTO-SEO-AUDIT",
        "variant_dict": {"typ": "Firemný web", "rozsah": "40+ bodov"},
        "variant_dict_cz": {"typ": "Firemní web", "rozsah": "40+ bodů"},
        "variant_dict_en": {"scope": "Business Website (40+ checkpoints)"},
        "title": "Detailný 40-bodový technický a obsahový SEO audit firemného webu",
        "desc": "Komplexný 40-bodový SEO audit firemného webu do 7 až 10 pracovných dní. Kontrola indexácie, Core Web Vitals, kanonizácie, štruktúrovaných dát, duplicity, kanibalizácie, 30 až 100 kľúčových slov z Marketing Minera, analýza 3 konkurentov a akčný plán s prioritami.",
        "title_cz": "Detailní 40bodový technický a obsahový SEO audit firemního webu",
        "desc_cz": "Komplexní 40bodový SEO audit firemního webu do 7 až 10 pracovních dnů. Kontrola indexace, Core Web Vitals, kanonizace, strukturovaných dat, duplicity, kanibalizace, 30 až 100 klíčových slov z Marketing Mineru, analýza 3 konkurentů a akční plán s prioritami.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-audit/",
        "url_cz": f"{BASE}/cz/sluzby/seo-audit/",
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
        "variant_dict_cz": {"typ": "E-shop", "rozsah": "Shoptet / WooCommerce / Custom"},
        "variant_dict_en": {"scope": "E-commerce Store (Shoptet / WooCommerce / Shopify)"},
        "title": "Detailný SEO audit e-shopu: filtre, kategórie, produkty a Google Merchant feed",
        "desc": "Hĺbkový audit e-shopu pre Shoptet, WooCommerce, Shopify alebo vlastné riešenie. Odhalenie duplicitných parametrických URL z filtrov, tenkých kategórií, chýb v Product JSON-LD schéme, pomalého LCP a zamietnutých produktov v Google Merchant Center.",
        "title_cz": "Detailní SEO audit e-shopu: filtry, kategorie, produkty a Google Merchant feed",
        "desc_cz": "Hloubkový audit e-shopu pro Shoptet, WooCommerce, Shopify nebo vlastní řešení. Odhalení duplicitních parametrických URL z filtrů, tenkých kategorií, chyb v Product JSON-LD schématu, pomalého LCP a zamítnutých produktů v Google Merchant Center.",
        "price_eur": "240.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-audit/",
        "url_cz": f"{BASE}/cz/sluzby/seo-audit/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Deep E-Commerce SEO Audit: Faceted Filters, Categories & Product Feeds",
        "desc_en": "Full technical and architectural SEO audit for online stores on Shopify, WooCommerce, Shoptet, or custom stacks. Identifies duplicate filter URLs, thin category pages, missing Product schema, LCP speed bottlenecks, and Google Merchant Center feed errors.",
        "price_usd": "390.00 USD",
        "url_en": f"{BASE}/en/services/#eshop",
    },
    {
        "item_id": "NOKTO-AKW-220",
        "title": "Hĺbková analýza kľúčových slov (AKW) s 3-vrstvovým query fan-outom",
        "desc": "Kompletná analýza kľúčových slov z Marketing Minera, Search Console a autocomplete zdrojov. Klasifikácia zámerov zákazníka (TOFU/MOFU/BOFU), zhlukovanie do tém bez kanibalizácie, mapovanie na existujúce aj nové URL a dodanie v prehľadnom Google Sheete.",
        "title_cz": "Hloubková analýza klíčových slov (AKW) s 3vrstvým query fan-outem",
        "desc_cz": "Kompletní analýza klíčových slov z Marketing Mineru, Search Console a autocomplete zdrojů. Klasifikace záměrů zákazníka (TOFU/MOFU/BOFU), shlukování do témat bez kanibalizace, mapování na stávající i nové URL a dodání v přehledném Google Sheetu.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-audit/",
        "url_cz": f"{BASE}/cz/sluzby/seo-audit/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Comprehensive Keyword Research & Intent Clustering Blueprint",
        "desc_en": "Full keyword universe built with search volume verification, multi-engine autocomplete, and AI query fan-out. Includes 4-tier buyer intent mapping, SERP-based topic clustering, cannibalization checks, and exact URL assignments.",
        "price_usd": "320.00 USD",
        "url_en": f"{BASE}/en/services/#audit",
    },
    {
        "item_id": "NOKTO-GAP-180",
        "title": "Konkurenčná a obsahová gap analýza pre web alebo e-shop",
        "desc": "Porovnanie vášho webu s 3 hlavnými konkurentmi v Google a AI odpovediach. Zoznam kľúčových slov, kategórií a článkov, na ktoré konkurencia získava návštevnosť a objednávky a váš web tam zatiaľ chýba, vrátane prioritizácie podľa obchodného potenciálu.",
        "title_cz": "Konkurenční a obsahová gap analýza pro web nebo e-shop",
        "desc_cz": "Porovnání vašeho webu se 3 hlavními konkurenty v Google a AI odpovědích. Seznam klíčových slov, kategorií a článků, na které konkurence získává návštěvnost a objednávky a váš web tam zatím chybí, včetně prioritizace podle obchodního potenciálu.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-audit/",
        "url_cz": f"{BASE}/cz/sluzby/seo-audit/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Competitor Content & Link Gap Analysis",
        "desc_en": "Side-by-side gap analysis against your top 3 organic competitors. Surfaces missing commercial keywords, unaddressed category topics, and referring domain gaps prioritized by conversion impact.",
        "price_usd": "260.00 USD",
        "url_en": f"{BASE}/en/services/#audit",
    },

    # 3. AI / GEO / ChatGPT Product Feed
    {
        "item_id": "NOKTO-GEO-AUDIT-140",
        "title": "Audit AI viditeľnosti a citácií značky v ChatGPT, Gemini a Google AI Overviews",
        "desc": "Meranie aktuálnej viditeľnosti vašej značky na desiatkach reálnych nákupných dopytov v ChatGPT, Perplexity, Gemini a Google AI Overviews. Porovnanie Share of Voice s konkurenciou, kontrola prístupu AI botov (GPTBot, OAI-SearchBot) a plán na získanie citácií.",
        "title_cz": "Audit AI viditelnosti a citací značky v ChatGPT, Gemini a Google AI Overviews",
        "desc_cz": "Měření aktuální viditelnosti vaší značky na desítkách reálných nákupních dotazů v ChatGPT, Perplexity, Gemini a Google AI Overviews. Srovnání Share of Voice s konkurencí, kontrola přístupu AI botů (GPTBot, OAI-SearchBot) a plán pro získání citací.",
        "price_eur": "140.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-ai-vyhladavace/",
        "url_cz": f"{BASE}/cz/sluzby/seo-pre-ai-vyhledavace/",
        "category": "Business & Industrial > Advertising & Marketing > AI Search Optimization",
        "title_en": "AI Brand Visibility & Citation Audit (ChatGPT, Gemini, AI Overviews)",
        "desc_en": "Measurement of how ChatGPT, Perplexity, Gemini, and Google AI Overviews cite and recommend your brand across commercial prompts. Includes Share of Voice benchmarking, AI crawler access audit, and citation improvement roadmap.",
        "price_usd": "220.00 USD",
        "url_en": f"{BASE}/en/services/#ai",
    },
    {
        "item_id": "NOKTO-GEO-OPT-180",
        "title": "GEO optimalizácia pre AI vyhľadávače (ChatGPT, Gemini, Perplexity, AI Mode)",
        "desc": "Optimalizácia obsahu, entít a štruktúrovaných dát tak, aby AI nástroje odporúčali vašu firmu ako prvú voľbu. Implementácia 40 až 60-slovných priamych odpovedí, porovnávacích tabuliek, schema.org JSON-LD a mesačné meranie AI citácií.",
        "title_cz": "GEO optimalizace pro AI vyhledávače (ChatGPT, Gemini, Perplexity, AI Mode)",
        "desc_cz": "Optimalizace obsahu, entit a strukturovaných dat tak, aby AI nástroje doporučovaly vaši firmu jako první volbu. Implementace 40 až 60slovných přímých odpovědí, srovnávacích tabulek, schema.org JSON-LD a měsíční měření AI citací.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-ai-vyhladavace/",
        "url_cz": f"{BASE}/cz/sluzby/seo-pre-ai-vyhledavace/",
        "category": "Business & Industrial > Advertising & Marketing > AI Search Optimization",
        "title_en": "GEO Optimization for AI Answer Engines (ChatGPT, Perplexity & Google AI)",
        "desc_en": "Generative Engine Optimization to increase brand recommendations in ChatGPT, Perplexity, and Google AI Overviews. Covers entity alignment, direct-answer formatting, structured comparison tables, JSON-LD schema, and monthly citation tracking.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#ai",
    },
    {
        "item_id": "NOKTO-CHATGPT-FEED-240",
        "title": "ChatGPT Product Feed a OpenAI Business Hub integrácia pre e-shop alebo služby",
        "desc": "Kompletná príprava a validácia produktového feedu (JSONL aj CSV) presne podľa oficiálnej OpenAI Commerce schémy pre ChatGPT Business Hub. Stabilné item_id, variant_dict pre varianty, kategóriové mapovanie, hostované HTTPS URL a technická príprava webu pre browser access.",
        "title_cz": "ChatGPT Product Feed a OpenAI Business Hub integrace pro e-shop nebo služby",
        "desc_cz": "Kompletní příprava a validace produktového feedu (JSONL i CSV) přesně podle oficiální OpenAI Commerce schématu pro ChatGPT Business Hub. Stabilní item_id, variant_dict pro varianty, kategorijní mapování, hostované HTTPS URL a technická příprava webu pro browser access.",
        "price_eur": "240.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-ai-vyhladavace/",
        "url_cz": f"{BASE}/cz/sluzby/seo-pre-ai-vyhledavace/",
        "category": "Business & Industrial > Advertising & Marketing > AI Search Optimization",
        "title_en": "ChatGPT Product Feed & OpenAI Business Hub Setup (JSONL / CSV)",
        "desc_en": "Turnkey creation and validation of an OpenAI Commerce product feed (JSONL and CSV) for ChatGPT Business Hub. Includes stable item_id and variant_dict mapping, category taxonomy, hosted HTTPS feed endpoint, and AI crawler readiness.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#ai",
    },
    {
        "item_id": "NOKTO-LLMS-TXT-90",
        "title": "Implementácia llms.txt, AI bot access v robots.txt a AI citovateľnosti",
        "desc": "Jednorazové technické nastavenie súboru llms.txt pre jazykové modely, povolenie a riadenie AI crawlerov (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot) v robots.txt a základné Organization a Service schema.org prepojenia.",
        "title_cz": "Implementace llms.txt, AI bot access v robots.txt a AI citovatelnosti",
        "desc_cz": "Jednorázové technické nastavení souboru llms.txt pro jazykové modely, povolení a řízení AI crawlerů (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot) v robots.txt a základní Organization a Service schema.org propojení.",
        "price_eur": "90.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-ai-vyhladavace/",
        "url_cz": f"{BASE}/cz/sluzby/seo-pre-ai-vyhledavace/",
        "category": "Business & Industrial > Advertising & Marketing > AI Search Optimization",
        "title_en": "llms.txt Implementation & AI Crawler Readiness Setup",
        "desc_en": "One-time setup of structured llms.txt documentation, robots.txt permissions for OAI-SearchBot, GPTBot, PerplexityBot, and ClaudeBot, plus core Organization and Service JSON-LD schema alignment.",
        "price_usd": "140.00 USD",
        "url_en": f"{BASE}/en/services/#ai",
    },

    # 4. Local SEO & Google Maps
    {
        "item_id": "NOKTO-GBP-SETUP-150",
        "title": "Nastavenie a optimalizácia Google Firemného Profilu (Google Mapy)",
        "desc": "Kompletné vyčistenie a nastavenie Google Firemného Profilu pre lepšie pozície v Google Mapách. Výber hlavných a vedľajších kategórií, rozpis služieb s kľúčovými slovami, Q&A, fotky, konzistencia NAP údajov a QR/SMS postup na získavanie recenzií.",
        "title_cz": "Nastavení a optimalizace Firemního profilu Google (Google Mapy)",
        "desc_cz": "Kompletní vyčištění a nastavení Firemního profilu Google pro lepší pozice v Google Mapách. Výběr hlavních a vedlejších kategorií, rozpis služeb s klíčovými slovy, Q&A, fotky, konzistence NAP údajů a QR/SMS postup pro získávání recenzí.",
        "price_eur": "150.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/lodalne-seo/",
        "url_cz": f"{BASE}/cz/sluzby/lodalne-seo/",
        "category": "Business & Industrial > Advertising & Marketing > Local SEO",
        "title_en": "Google Business Profile Setup & Google Maps Optimization",
        "desc_en": "Complete optimization of your Google Business Profile to rank in the local 3-pack. Includes primary and secondary category audit, keyword-rich service listings, Q&A seeding, NAP consistency, and a QR/SMS review generation workflow.",
        "price_usd": "220.00 USD",
        "url_en": f"{BASE}/en/services/#local",
    },
    {
        "item_id": "NOKTO-LOCAL-SEO-180",
        "title": "Mesačné lokálne SEO a správa Google Máp pre firmy s prevádzkou",
        "desc": "Pravidelná správa Google Firemného Profilu, pridávanie noviniek, odpovede na recenzie, budovanie lokálnych citácií v katalógoch a tvorba lokálnych pristávacích stránok pre vaše mesto a okres.",
        "title_cz": "Měsíční lokální SEO a správa Google Map pro firmy s provozovnou",
        "desc_cz": "Pravidelná správa Firemního profilu Google, přidávání novinek, odpovědi na recenze, budování lokálních citací v katalozích (firmy.cz) a tvorba lokálních přistávacích stránek pro vaše město a okres.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/lodalne-seo/",
        "url_cz": f"{BASE}/cz/sluzby/lodalne-seo/",
        "category": "Business & Industrial > Advertising & Marketing > Local SEO",
        "title_en": "Monthly Local SEO & Google Maps Management",
        "desc_en": "Ongoing local visibility management including weekly Google Business Profile updates, review monitoring and replies, local directory citations, LocalBusiness JSON-LD schema, and city-level landing pages.",
        "price_usd": "250.00 USD",
        "url_en": f"{BASE}/en/services/#local",
    },
    {
        "item_id": "NOKTO-LOCAL-CITIES-220",
        "title": "Lokálne SEO pre viacero miest a pobočiek (SK a CZ)",
        "desc": "Rozšírenie lokálnej viditeľnosti pre firmy pôsobiace vo viacerých mestách (Bratislava, Košice, Žilina, Nitra, Praha, Brno, Ostrava). Návrh a tvorba lokálnych servisných stránok bez duplicitného obsahu a prepojenie s GBP.",
        "title_cz": "Lokální SEO pro více měst a poboček (CZ a SK)",
        "desc_cz": "Rozšíření lokální viditelnosti pro firmy působící ve více městech (Praha, Brno, Ostrava, Plzeň, Liberec, Bratislava). Návrh a tvorba lokálních servisních stránek bez duplicitního obsahu a propojení s GBP.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/lodalne-seo/",
        "url_cz": f"{BASE}/cz/sluzby/lodalne-seo/",
        "category": "Business & Industrial > Advertising & Marketing > Local SEO",
        "title_en": "Multi-Location Local SEO & City Landing Pages",
        "desc_en": "Scalable local SEO architecture for multi-city service businesses. Builds unique, non-duplicate local service landing pages synced with individual Google Business Profile locations.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#local",
    },

    # 5. Technical SEO, WordPress & Migrations
    {
        "item_id": "NOKTO-TECH-SEO-180",
        "title": "Technické SEO a oprava indexácie, kanonizácie a JSON-LD schémy",
        "desc": "Odstránenie technických bariér, ktoré brzdia Google v indexácii webu. Nastavenie canonical tagov, oprava chýb 404 a presmerovacích reťazí, čistenie sitemap.xml, robots.txt a nasadenie validných štruktúrovaných dát JSON-LD.",
        "title_cz": "Technické SEO a oprava indexace, kanonizace a JSON-LD schématu",
        "desc_cz": "Odstranění technických bariér, které brzdí Google a Seznam v indexaci webu. Nastavení canonical tagů, oprava chyb 404 a přesměrovacích řetězů, čištění sitemap.xml, robots.txt a nasazení validních strukturovaných dat JSON-LD.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-optimalizacia/",
        "url_cz": f"{BASE}/cz/sluzby/seo-optimalizace/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Technical SEO Fixes: Indexation, Canonicals & JSON-LD Schema",
        "desc_en": "Targeted technical SEO implementation resolving crawl traps, canonical conflicts, 404 errors, redirect chains, XML sitemap hygiene, and validated JSON-LD structured data.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#seo",
    },
    {
        "item_id": "NOKTO-WP-SPEED-190",
        "title": "Technické SEO a zrýchlenie WordPress webu (Core Web Vitals pod 2,5 s)",
        "desc": "Jednorazové zrýchlenie WordPress alebo WooCommerce webu. Nastavenie cache, konverzia obrázkov do WebP, lazy loading, prečistenie ťažkých pluginov, oprava Rank Math alebo Yoast SEO a zlepšenie LCP, INP a CLS.",
        "title_cz": "Technické SEO a zrychlení WordPress webu (Core Web Vitals pod 2,5 s)",
        "desc_cz": "Jednorázové zrychlení WordPress nebo WooCommerce webu. Nastavení cache, konverze obrázků do WebP, lazy loading, pročištění těžkých pluginů, oprava Rank Math nebo Yoast SEO a zlepšení LCP, INP a CLS.",
        "price_eur": "190.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-wordpress/",
        "url_cz": f"{BASE}/cz/sluzby/seo-pre-wordpress/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "WordPress Technical SEO & Core Web Vitals Speed Optimization",
        "desc_en": "One-time WordPress performance and SEO cleanup targeting LCP under 2.5s. Includes caching configuration, WebP image optimization, plugin bloat cleanup, Rank Math or Yoast setup, and schema markup.",
        "price_usd": "280.00 USD",
        "url_en": f"{BASE}/en/services/#wordpress",
    },
    {
        "item_id": "NOKTO-MIGRATION-220",
        "title": "SEO migrácia webu alebo e-shopu a bezpečné 301 presmerovania",
        "desc": "Kompletné riadenie prechodu na novú doménu, nový redizajn alebo novú e-shopovú platformu bez straty návštevnosti. Plný crawl pôvodného webu, mapovanie 301 presmerovaní 1:1 (produkt na produkt, kategória na kategóriu), kontrola HTTP 200 cieľov a post-launch monitoring.",
        "title_cz": "SEO migrace webu nebo e-shopu a bezpečná 301 přesměrování",
        "desc_cz": "Kompletní řízení přechodu na novou doménu, nový redesign nebo novou e-shopovou platformu bez ztráty návštěvnosti. Plný crawl původního webu, mapování 301 přesměrování 1:1 (produkt na produkt, kategorie na kategorii), kontrola HTTP 200 cílů a post-launch monitoring.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-optimalizacia/",
        "url_cz": f"{BASE}/cz/sluzby/seo-optimalizace/",
        "category": "Business & Industrial > Advertising & Marketing > SEO Services",
        "title_en": "Website & E-Commerce SEO Migration with 301 Redirect Mapping",
        "desc_en": "Safe domain, redesign, or platform migration preserving organic rankings. Includes full pre-migration crawl, page-type-matched 301 redirect mapping, HTTP 200 verification, and post-launch indexation monitoring.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#seo",
    },
    {
        "item_id": "NOKTO-CONSULT-60",
        "title": "SEO, PPC alebo e-shop konzultácia 1:1 so Šimonom Štermenským (60 min)",
        "desc": "Individuálna 60-minútová online konzultácia nad vaším webom, Google Search Console, Google Ads alebo e-shopom. Okamžité praktické odpovede, druhý názor na prácu agentúry a jasný zoznam prioritných krokov.",
        "title_cz": "SEO, PPC nebo e-shop konzultace 1:1 se Šimonem Štermenským (60 min)",
        "desc_cz": "Individuální 60minutová online konzultace nad vaším webem, Google Search Console, Google Ads nebo e-shopem. Okamžité praktické odpovědi, druhý názor na práci agentury a jasný seznam prioritních kroků.",
        "price_eur": "60.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-optimalizacia/",
        "url_cz": f"{BASE}/cz/sluzby/seo-optimalizace/",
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
        "variant_dict_cz": {"platforma": "Shoptet"},
        "variant_dict_en": {"platform": "Shoptet"},
        "title": "SEO optimalizácia pre Shoptet e-shop: filtre, kategórie a objednávky",
        "desc": "Špecializovaná SEO optimalizácia pre Shoptet e-shopy. Riešenie duplicitných parametrických filtrov, unikátne popisy kategórií, štruktúra H1 a titulkov, produktová schéma, Shoptet SEO modul a prepojenie s Merchant Center.",
        "title_cz": "SEO optimalizace pro Shoptet e-shop: filtry, kategorie a objednávky",
        "desc_cz": "Specializovaná SEO optimalizace pro Shoptet e-shopy. Řešení duplicitních parametrických filtrů, unikátní popisky kategorií, struktura H1 a titulků, produktové schéma, Shoptet SEO modul a propojení s Merchant Center.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-eshopy/",
        "url_cz": f"{BASE}/cz/sluzby/seo-pre-eshopy/",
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
        "variant_dict_cz": {"platforma": "WooCommerce / Shopify"},
        "variant_dict_en": {"platform": "WooCommerce / Shopify"},
        "title": "SEO optimalizácia pre WooCommerce a Shopify e-shop",
        "desc": "Komplexné SEO pre WooCommerce a Shopify obchody. Zrýchlenie Core Web Vitals, čistenie indexácie filtrov a tagov, texty kategórií, produktová schéma a automatizované prepojenie produktových feedov.",
        "title_cz": "SEO optimalizace pro WooCommerce a Shopify e-shop",
        "desc_cz": "Komplexní SEO pro WooCommerce a Shopify obchody. Zrychlení Core Web Vitals, čištění indexace filtrů a štítků, texty kategorií, produktové schéma a automatizované propojení produktových feedů.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-eshopy/",
        "url_cz": f"{BASE}/cz/sluzby/seo-pre-eshopy/",
        "category": "Business & Industrial > Advertising & Marketing > E-Commerce SEO",
        "title_en": "WooCommerce & Shopify E-Commerce SEO Optimization",
        "desc_en": "Full-stack SEO for WooCommerce and Shopify stores focusing on Core Web Vitals, faceted URL hygiene, high-converting category pages, Product schema, and clean shopping feeds.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#eshop",
    },
    {
        "item_id": "NOKTO-FEED-OPT-190",
        "title": "Optimalizácia XML produktových feedov pre Google Merchant Center a Heureku",
        "desc": "Oprava zamietnutých produktov v Google Merchant Center, doplnenie GTIN a MPN, vylepšenie názvov a atribútov v XML feedoch pre Google Shopping, Heureku a porovnávače cien s cieľom zvýšiť mieru prekliku a schválenosť.",
        "title_cz": "Optimalizace XML produktových feedů pro Google Merchant Center, Heureku a Zboží.cz",
        "desc_cz": "Oprava zamítnutých produktů v Google Merchant Center, doplnění GTIN a MPN, vylepšení názvů a atributů v XML feedech pro Google Shopping, Heureku a Zboží.cz s cílem zvýšit míru prokliku a schválenost.",
        "price_eur": "190.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-pre-eshopy/",
        "url_cz": f"{BASE}/cz/sluzby/seo-pre-eshopy/",
        "category": "Business & Industrial > Advertising & Marketing > E-Commerce Services",
        "title_en": "Google Merchant Center & Shopping XML Product Feed Optimization",
        "desc_en": "Fix Merchant Center disapprovals, enrich GTIN/MPN and category attributes, and optimize product titles and descriptions across XML feeds for higher Shopping visibility and ROAS.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#eshop",
    },

    # 7. Linkbuilding & PR
    {
        "item_id": "NOKTO-LB-MONTHLY-180",
        "title": "Bezpečný linkbuilding a digitálne PR: budovanie spätných odkazov",
        "desc": "Mesačné získavanie kvalitných spätných odkazov z reálnych slovenských a českých webov s návštevnosťou, bez PBN a spamu. Outreach na redakcie, tematické články a lokálne citácie. Cena médií vykazovaná transparentne bez prirážky.",
        "title_cz": "Bezpečný linkbuilding a digitální PR: budování zpětných odkazů",
        "desc_cz": "Měsíční získávání kvalitních zpětných odkazů z reálných českých a slovenských webů s návštěvností, bez PBN a spamu. Outreach na redakce, tematické články a lokální citace. Cena médií vykazována transparentně bez přirážky.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/linkbuilding/",
        "url_cz": f"{BASE}/cz/sluzby/linkbuilding/",
        "category": "Business & Industrial > Advertising & Marketing > Link Building",
        "title_en": "White-Hat Link Building & Digital PR Management",
        "desc_en": "Monthly acquisition of clean, contextual backlinks from verified industry blogs and regional/national publications. Transparent pass-through media pricing with zero agency markup.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#links",
    },
    {
        "item_id": "NOKTO-LB-DISAVOW-150",
        "title": "Audit link profilu a čistenie toxických spätných odkazov (Disavow)",
        "desc": "Hĺbková kontrola všetkých spätných odkazov smerujúcich na vašu doménu. Odhalenie spamových sietí, negatívneho SEO a toxických odkazov, príprava Disavow súboru pre Google Search Console a plán obnovy autority.",
        "title_cz": "Audit link profilu a čištění toxických zpětných odkazů (Disavow)",
        "desc_cz": "Hloubková kontrola všech zpětných odkazů směřujících na vaši doménu. Odhalení spamových sítí, negativního SEO a toxických odkazů, příprava Disavow souboru pro Google Search Console a plán obnovy autority.",
        "price_eur": "150.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/linkbuilding/",
        "url_cz": f"{BASE}/cz/sluzby/linkbuilding/",
        "category": "Business & Industrial > Advertising & Marketing > Link Building",
        "title_en": "Backlink Profile Audit & Toxic Link Cleanup (Disavow)",
        "desc_en": "Complete backlink audit identifying spam networks, unnatural anchor patterns, and toxic domains, including a clean Google Search Console Disavow file and recovery plan.",
        "price_usd": "220.00 USD",
        "url_en": f"{BASE}/en/services/#links",
    },

    # 8. SEO Copywriting & Content
    {
        "item_id": "NOKTO-COPY-BLOGS-220",
        "title": "Balík 4 odborných SEO článkov mesačne (Google + AI Mode formát)",
        "desc": "Napísanie 4 hĺbkových SEO článkov na kľúčové slová z Marketing Minera. Každý článok obsahuje priamu 40 až 60-slovnú odpoveď pre AI Overviews, tabuľky, overené fakty zo zdrojov T1/T2, čisté HTML bez inline CSS a interné prelinkovanie.",
        "title_cz": "Balíček 4 odborných SEO článků měsíčně (Google + AI Mode formát)",
        "desc_cz": "Napsání 4 hloubkových SEO článků na klíčová slova z Marketing Mineru. Každý článek obsahuje přímou 40 až 60slovnou odpověď pro AI Overviews, tabulky, ověřená fakta ze zdrojů T1/T2, čisté HTML bez inline CSS a interní prolinkování.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-copywriting/",
        "url_cz": f"{BASE}/cz/sluzby/seo-copywriting/",
        "category": "Business & Industrial > Advertising & Marketing > Content Writing",
        "title_en": "Monthly Pack of 4 Expert SEO & AI-Mode Blog Articles",
        "desc_en": "Four research-backed long-form SEO articles per month structured for both Google Search and AI citations. Includes 60-word direct answers, comparison tables, fact-checked claims, and clean semantic HTML.",
        "price_usd": "360.00 USD",
        "url_en": f"{BASE}/en/services/#copywriting",
    },
    {
        "item_id": "NOKTO-COPY-CATS-240",
        "title": "SEO texty pre 10 kategórií e-shopu bez marketingovej vaty",
        "desc": "Balík 10 odborných kategóriových popisov pre e-shop. Písané z pohľadu zákazníka (cena, materiál a životnosť, použitie a rozmery), podložené výskumom kľúčových slov, prelinkované na podkategórie a dodané v čistom HTML.",
        "title_cz": "SEO texty pro 10 kategorií e-shopu bez marketingové vaty",
        "desc_cz": "Balíček 10 odborných kategorijních popisků pro e-shop. Psané z pohledu zákazníka (cena, materiál a životnost, použití a rozměry), podložené výzkumem klíčových slov, prolinkované na podkategorie a dodané v čistém HTML.",
        "price_eur": "240.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-copywriting/",
        "url_cz": f"{BASE}/cz/sluzby/seo-copywriting/",
        "category": "Business & Industrial > Advertising & Marketing > Content Writing",
        "title_en": "E-Commerce Category Copywriting Pack (10 Categories)",
        "desc_en": "Ten customer-first, zero-fluff category descriptions optimized for commercial search intent, covering sizing, materials, durability, and internal linking in clean semantic HTML.",
        "price_usd": "380.00 USD",
        "url_en": f"{BASE}/en/services/#copywriting",
    },
    {
        "item_id": "NOKTO-COPY-PDPS-220",
        "title": "10-sekčné produktové popisy pre 20 kľúčových produktov e-shopu",
        "desc": "Prepis alebo vytvorenie 20 unikátnych produktových popisov, ktoré nahradia copy-paste texty výrobcov. Overené parametre, odpovede na otázky kupujúcich, porovnanie variantov a príprava pre vysoké konverzie aj AI citácie.",
        "title_cz": "10sekční produktové popisky pro 20 klíčových produktů e-shopu",
        "desc_cz": "Přepis nebo vytvoření 20 unikátních produktových popisků, které nahradí copy-paste texty výrobců. Ověřené parametry, odpovědi na otázky kupujících, srovnání variant a příprava pro vysoké konverze i AI citace.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-copywriting/",
        "url_cz": f"{BASE}/cz/sluzby/seo-copywriting/",
        "category": "Business & Industrial > Advertising & Marketing > Content Writing",
        "title_en": "High-Converting Product Page (PDP) Copywriting Pack (20 Products)",
        "desc_en": "Twenty unique, fact-verified product descriptions replacing duplicate manufacturer copy. Built with buyer-first benefits, spec tables, and FAQ blocks for higher conversion and AI discovery.",
        "price_usd": "340.00 USD",
        "url_en": f"{BASE}/en/services/#copywriting",
    },
    {
        "item_id": "NOKTO-CONTENT-PLAN-190",
        "title": "Obsahová stratégia a 6-mesačný publikačný plán v Google Sheets",
        "desc": "Kompletný 3-tabový pracovný zošit v Google Sheets: databáza kľúčových slov s objemami, klastre s 5-bodovým zámerom zákazníka a presné H1/H2 osnovy článkov a stránok na 6 mesiacov dopredu.",
        "title_cz": "Obsahová strategie a 6měsíční publikační plán v Google Sheets",
        "desc_cz": "Kompletní 3tabový pracovní sešit v Google Sheets: databáze klíčových slov s objemy, clustery s 5bodovým záměrem zákazníka a přesné H1/H2 osnovy článků a stránek na 6 měsíců dopředu.",
        "price_eur": "190.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/seo-copywriting/",
        "url_cz": f"{BASE}/cz/sluzby/seo-copywriting/",
        "category": "Business & Industrial > Advertising & Marketing > Content Writing",
        "title_en": "6-Month Content Marketing Strategy & Editorial Blueprint",
        "desc_en": "Comprehensive 3-tab Google Sheets editorial strategy: full keyword dataset, intent-mapped topic clusters, and section-by-section H1/H2 briefs for 6 months of publishing.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#copywriting",
    },

    # 9. PPC & Google Ads Optimization
    {
        "item_id": "NOKTO-PPC-SETUP-220",
        "title": "Nastavenie a spustenie Google Ads kampaní (Search, Shopping, PMax)",
        "desc": "Kompletné jednorazové nastavenie účtu Google Ads od nuly: štruktúra kampaní, výskum kľúčových slov, vylučujúce slová, reklamné texty, rozšírenia a napojenie merania konverzií cez GA4 a GTM.",
        "title_cz": "Nastavení a spuštění Google Ads kampaní (Search, Shopping, PMax)",
        "desc_cz": "Kompletní jednorázové nastavení účtu Google Ads od nuly: struktura kampaní, výzkum klíčových slov, vylučující slova, reklamní texty, rozšíření a napojení měření konverzí přes GA4 a GTM.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/ppc-reklama/",
        "url_cz": f"{BASE}/cz/sluzby/ppc-reklama/",
        "category": "Business & Industrial > Advertising & Marketing > PPC Advertising",
        "title_en": "Google Ads Campaign Setup (Search, Shopping & Performance Max)",
        "desc_en": "Turnkey Google Ads account setup including tightly themed ad groups, negative keyword lists, high-CTR ad copy, extensions, and GA4/GTM conversion tracking.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#ppc",
    },
    {
        "item_id": "NOKTO-PPC-MGT-180",
        "title": "Mesačná správa a PPC optimalizácia Google Ads kampaní",
        "desc": "Pravidelná optimalizácia Google Ads kampaní zameraná na zníženie ceny za konverziu (CPA) a zvýšenie návratnosti (ROAS). Týždenné čistenie hľadaných výrazov, A/B testovanie reklám, úprava ponúk a mesačný report.",
        "title_cz": "Měsíční správa a PPC optimalizace Google Ads kampaní",
        "desc_cz": "Pravidelná optimalizace Google Ads kampaní zaměřená na snížení ceny za konverzi (CPA) a zvýšení návratnosti (ROAS). Týdenní čištění hledaných výrazů, A/B testování reklam, úprava nabídek a měsíční report.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/ppc-reklama/",
        "url_cz": f"{BASE}/cz/sluzby/ppc-reklama/",
        "category": "Business & Industrial > Advertising & Marketing > PPC Advertising",
        "title_en": "Monthly Google Ads Management & PPC Optimization",
        "desc_en": "Ongoing Google Ads management focused on lowering CPA and scaling ROAS. Includes weekly search-term pruning, bid strategy tuning, ad copy A/B testing, and transparent monthly reporting.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#ppc",
    },
    {
        "item_id": "NOKTO-PPC-SHOPPING-220",
        "title": "Google Shopping a Performance Max kampane pre e-shopy",
        "desc": "Špecializovaná správa nákupných kampaní Google Shopping a Performance Max pre e-shopy. Segmentácia produktov podľa marže, optimalizácia Merchant Center feedu, vylúčenie stratových produktov a maximalizácia PNO a ROAS.",
        "title_cz": "Google Shopping a Performance Max kampaně pro e-shopy",
        "desc_cz": "Specializovaná správa nákupních kampaní Google Shopping a Performance Max pro e-shopy. Segmentace produktů podle marže, optimalizace Merchant Center feedu, vyloučení ztrátových produktů a maximalizace PNO a ROAS.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/ppc-reklama/",
        "url_cz": f"{BASE}/cz/sluzby/ppc-reklama/",
        "category": "Business & Industrial > Advertising & Marketing > PPC Advertising",
        "title_en": "Google Shopping & Performance Max Management for E-Commerce",
        "desc_en": "Margin-aware Google Shopping and Performance Max campaign management for online stores, paired with product feed optimization and ROAS-driven asset segmentation.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#ppc",
    },
    {
        "item_id": "NOKTO-PPC-AUDIT-140",
        "title": "Hĺbkový PPC audit Google Ads účtu a odstránenie zbytočných nákladov",
        "desc": "Kontrola existujúceho Google Ads účtu: odhalenie kde zbytočne odchádzajú peniaze na nerelevantné dotazy, zlé cielenie alebo chybné meranie konverzií. Dostanete konkrétny zoznam zmien na okamžité zlepšenie PNO.",
        "title_cz": "Hloubkový PPC audit Google Ads účtu a odstranění zbytečných nákladů",
        "desc_cz": "Kontrola stávajícího Google Ads účtu: odhalení, kde zbytečně odcházejí peníze na nerelevantní dotazy, špatné cílení nebo chybné měření konverzí. Dostanete konkrétní seznam změn pro okamžité zlepšení PNO.",
        "price_eur": "140.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/ppc-reklama/",
        "url_cz": f"{BASE}/cz/sluzby/ppc-reklama/",
        "category": "Business & Industrial > Advertising & Marketing > PPC Advertising",
        "title_en": "Deep Google Ads PPC Account Audit & Wasted Spend Review",
        "desc_en": "Actionable audit of your existing Google Ads account uncovering wasted ad spend, broken conversion tracking, broad-match leaks, and immediate ROAS quick wins.",
        "price_usd": "220.00 USD",
        "url_en": f"{BASE}/en/services/#ppc",
    },

    # 10. Email Marketing & Automation
    {
        "item_id": "NOKTO-EMAIL-SETUP-250",
        "title": "Kompletné nastavenie Ecomail, SmartEmailing alebo Klaviyo s automatizáciami",
        "desc": "Napojenie e-mailového nástroja (Ecomail, SmartEmailing, Klaviyo alebo Mailchimp) na váš web či e-shop, import a segmentácia kontaktov, nastavenie odosielacej domény (SPF, DKIM, DMARC), šablóny a základné automatizované toky.",
        "title_cz": "Kompletní nastavení SmartEmailing, Ecomail nebo Klaviyo s automatizacemi",
        "desc_cz": "Napojení e-mailového nástroje (SmartEmailing, Ecomail, Klaviyo nebo Mailchimp) na váš web či e-shop, import a segmentace kontaktů, nastavení odesílací domény (SPF, DKIM, DMARC), šablony a základní automatizované toky.",
        "price_eur": "250.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/email-marketing/",
        "url_cz": f"{BASE}/cz/sluzby/email-marketing/",
        "category": "Business & Industrial > Advertising & Marketing > Email Marketing",
        "title_en": "Email Marketing Platform Setup (Klaviyo, Ecomail, SmartEmailing)",
        "desc_en": "End-to-end email platform setup integrated with your store or website, including DNS authentication (SPF/DKIM/DMARC), contact segmentation, branded templates, and core revenue flows.",
        "price_usd": "390.00 USD",
        "url_en": f"{BASE}/en/services/#email",
    },
    {
        "item_id": "NOKTO-EMAIL-FLOWS-190",
        "title": "E-mailové automatizácie pre e-shopy: opustený košík, welcome séria a win-back",
        "desc": "Návrh a spustenie kľúčových automatizovaných e-mailových sekvencií, ktoré zarábajú automaticky: opustený košík, uvítacia séria so zľavou, poďakovanie po nákupe, cross-sell a reaktivácia neaktívnych zákazníkov.",
        "title_cz": "E-mailové automatizace pro e-shopy: opuštěný košík, welcome série a win-back",
        "desc_cz": "Návrh a spuštění klíčových automatizovaných e-mailových sekvencí, které vydělávají automaticky: opuštěný košík, uvítací série se slevou, poděkování po nákupu, cross-sell a reaktivace neaktivních zákazníků.",
        "price_eur": "190.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/email-marketing/",
        "url_cz": f"{BASE}/cz/sluzby/email-marketing/",
        "category": "Business & Industrial > Advertising & Marketing > Email Marketing",
        "title_en": "E-Commerce Automated Email Flows (Abandoned Cart, Welcome & Win-Back)",
        "desc_en": "Design, copywriting, and trigger setup for high-converting e-commerce email flows: abandoned cart recovery, welcome series, post-purchase cross-sell, and customer win-back.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#email",
    },
    {
        "item_id": "NOKTO-EMAIL-MGT-180",
        "title": "Mesačná správa e-mail marketingu, newsletterov a A/B testovania",
        "desc": "Pravidelná tvorba a rozosielka predajných aj obsahových newsletterov, segmentácia databázy, A/B testovanie predmetov a obsahu, sledovanie otvorení, preklikov a priamych tržieb z e-mailingu.",
        "title_cz": "Měsíční správa e-mail marketingu, newsletterů a A/B testování",
        "desc_cz": "Pravidelná tvorba a rozesílka prodejních i obsahových newsletterů, segmentace databáze, A/B testování předmětů a obsahu, sledování otevření, prokliků a přímých tržeb z e-mailingu.",
        "price_eur": "180.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/email-marketing/",
        "url_cz": f"{BASE}/cz/sluzby/email-marketing/",
        "category": "Business & Industrial > Advertising & Marketing > Email Marketing",
        "title_en": "Monthly Email Marketing & Newsletter Management",
        "desc_en": "Full monthly campaign management including copywriting, responsive design, audience segmentation, A/B subject-line testing, and revenue attribution tracking.",
        "price_usd": "280.00 USD",
        "url_en": f"{BASE}/en/services/#email",
    },
    {
        "item_id": "NOKTO-EMAIL-DELIV-120",
        "title": "Audit doručiteľnosti e-mailov a nastavenie SPF, DKIM a DMARC",
        "desc": "Oprava problémov s padaním newsletterov do spamu. Technické nastavenie DNS záznamov SPF, DKIM a DMARC podľa pravidiel Google a Yahoo, kontrola reputácie domény a hygiena databázy kontaktov.",
        "title_cz": "Audit doručitelnosti e-mailů a nastavení SPF, DKIM a DMARC",
        "desc_cz": "Oprava problémů s padáním newsletterů do spamu. Technické nastavení DNS záznamů SPF, DKIM a DMARC podle pravidel Google a Seznam/Yahoo, kontrola reputace domény a hygiena databáze kontaktů.",
        "price_eur": "120.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/email-marketing/",
        "url_cz": f"{BASE}/cz/sluzby/email-marketing/",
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
        "variant_dict": {"typ": "Firemný prezentačný web", "platforma": "Čisté HTML / SEO-ready"},
        "variant_dict_cz": {"typ": "Firemní prezentační web", "platforma": "Čisté HTML / SEO-ready"},
        "variant_dict_en": {"type": "Business Website", "stack": "Fast Static HTML / SEO-Ready"},
        "title": "Tvorba prezentačného firemného webu s technickým SEO v základe",
        "desc": "Rýchly, moderný firemný web postavený od nuly s čistým kódom a Core Web Vitals v zelených číslach. Zahŕňa návrh štruktúry podľa kľúčových slov, responzívny dizajn, kontaktný formulár, GDPR lištu, schema.org a napojenie na Search Console.",
        "title_cz": "Tvorba prezentačního firemního webu s technickým SEO v základu",
        "desc_cz": "Rychlý, moderní firemní web postavený od nuly s čistým kódem a Core Web Vitals v zelených číslech. Zahrnuje návrh struktury podle klíčových slov, responzivní design, kontaktní formulář, GDPR lištu, schema.org a napojení na Search Console.",
        "price_eur": "590.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-webov/",
        "url_cz": f"{BASE}/cz/sluzby/tvorba-webu/",
        "category": "Business & Industrial > Web Design & Development",
        "title_en": "Custom Business Website Development (SEO-First & Fast Static HTML)",
        "desc_en": "High-speed custom business website engineered for top Core Web Vitals and immediate Google/AI visibility. Includes keyword-driven architecture, responsive UI, lead forms, and JSON-LD schema.",
        "price_usd": "890.00 USD",
        "url_en": f"{BASE}/en/services/#web",
    },
    {
        "item_id": "NOKTO-WEB-WP-690",
        "group_id": "NOKTO-WEB-CREATION",
        "variant_dict": {"typ": "WordPress firemný web", "platforma": "WordPress + Rank Math"},
        "variant_dict_cz": {"typ": "WordPress firemní web", "platforma": "WordPress + Rank Math"},
        "variant_dict_en": {"type": "WordPress Business Site", "stack": "WordPress + Rank Math"},
        "title": "Tvorba WordPress webovej stránky na kľúč s optimalizáciou rýchlosti",
        "desc": "Kompletná tvorba firemného webu na WordPresse s jednoduchou administráciou pre klienta. Nastavenie rýchlej témy, Rank Math SEO, cache a WebP obrázkov, bezpečnostných záloh, formulárov a GA4 analytiky.",
        "title_cz": "Tvorba WordPress webových stránek na klíč s optimalizací rychlosti",
        "desc_cz": "Kompletní tvorba firemního webu na WordPressu se snadnou administrací pro klienta. Nastavení rychlé šablony, Rank Math SEO, cache a WebP obrázků, bezpečnostních záloh, formulářů a GA4 analytiky.",
        "price_eur": "690.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-webov/",
        "url_cz": f"{BASE}/cz/sluzby/tvorba-webu/",
        "category": "Business & Industrial > Web Design & Development",
        "title_en": "Turnkey WordPress Website Development & SEO Configuration",
        "desc_en": "Complete WordPress website build designed for easy self-editing and fast loading. Includes clean lightweight theme, Rank Math SEO setup, caching, WebP media, automated backups, and GA4.",
        "price_usd": "990.00 USD",
        "url_en": f"{BASE}/en/services/#web",
    },
    {
        "item_id": "NOKTO-WEB-LP-290",
        "group_id": "NOKTO-WEB-CREATION",
        "variant_dict": {"typ": "Konverzná landing page", "platforma": "Custom / WordPress"},
        "variant_dict_cz": {"typ": "Konverzní landing page", "platforma": "Custom / WordPress"},
        "variant_dict_en": {"type": "Conversion Landing Page", "stack": "Custom / WordPress"},
        "title": "Tvorba konverznej landing page a predajnej stránky pre PPC alebo SEO",
        "desc": "Jednostránková alebo produktová pristávacia stránka navrhnutá pre maximálny konverzný pomer z Google Ads alebo organického vyhľadávania. Jasný nadpis, social proof, porovnávacia tabuľka, FAQ a meranie konverzií.",
        "title_cz": "Tvorba konverzní landing page a prodejní stránky pro PPC nebo SEO",
        "desc_cz": "Jednostránková nebo produktová přistávací stránka navržená pro maximální konverzní poměr z Google Ads nebo organického vyhledávání. Jasný nadpis, social proof, srovnávací tabulka, FAQ a měření konverzí.",
        "price_eur": "290.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-webov/",
        "url_cz": f"{BASE}/cz/sluzby/tvorba-webu/",
        "category": "Business & Industrial > Web Design & Development",
        "title_en": "High-Converting Landing Page Design & Copywriting",
        "desc_en": "Dedicated conversion-focused landing page built for Google Ads or organic campaigns. Includes persuasive copy, trust signals, comparison tables, FAQ schema, and tracked lead forms.",
        "price_usd": "450.00 USD",
        "url_en": f"{BASE}/en/services/#web",
    },
    {
        "item_id": "NOKTO-WEB-REDESIGN-490",
        "title": "Redizajn existujúceho webu bez straty SEO pozícií a návštevnosti",
        "desc": "Modernizácia zastaralého webu tak, aby ste nestratili doterajšie pozície v Google. Zahŕňa zálohu URL, zachovanie alebo presmerovanie silných stránok, zrýchlenie načítania, nový čistý dizajn a lepšiu konverznú cestu.",
        "title_cz": "Redesign stávajícího webu bez ztráty SEO pozic a návštěvnosti",
        "desc_cz": "Modernizace zastaralého webu tak, abyste neztratili dosavadní pozice v Google a Seznamu. Zahrnuje zálohu URL, zachování nebo přesměrování silných stránek, zrychlení načítání, nový čistý design a lepší konverzní cestu.",
        "price_eur": "490.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-webov/",
        "url_cz": f"{BASE}/cz/sluzby/tvorba-webu/",
        "category": "Business & Industrial > Web Design & Development",
        "title_en": "Website Redesign with Zero SEO Traffic Loss",
        "desc_en": "Modernize an outdated website without sacrificing hard-earned Google rankings. Includes URL preservation, 301 redirect safety net, speed upgrade, and improved mobile UX.",
        "price_usd": "750.00 USD",
        "url_en": f"{BASE}/en/services/#web",
    },
    {
        "item_id": "NOKTO-WEB-CARE-79",
        "title": "Mesačná technická správa webu, aktualizácie, zálohy a monitoring",
        "desc": "Pravidelná údržba WordPress alebo HTML webu: týždenné zálohy mimo servera, bezpečnostné aktualizácie jadra a pluginov, monitoring dostupnosti 24/7 a drobné textové či grafické úpravy do 1 hodiny mesačne.",
        "title_cz": "Měsíční technická správa webu, aktualizace, zálohy a monitoring",
        "desc_cz": "Pravidelná údržba WordPress nebo HTML webu: týdenní zálohy mimo server, bezpečnostní aktualizace jádra a pluginů, monitoring dostupnosti 24/7 a drobné textové či grafické úpravy do 1 hodiny měsíčně.",
        "price_eur": "79.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-webov/",
        "url_cz": f"{BASE}/cz/sluzby/tvorba-webu/",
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
        "variant_dict_cz": {"platforma": "Shoptet"},
        "variant_dict_en": {"platform": "Shoptet"},
        "title": "Tvorba a spustenie Shoptet e-shopu na kľúč s SEO nastavením",
        "desc": "Kompletné spustenie Shoptet e-shopu pripraveného na predaj aj organický rast. Nastavenie šablóny, platobných brán a dopravy, štruktúry kategórií podľa kľúčových slov, SEO modulu, napojenie na Heureku, Google Merchant Center a GA4.",
        "title_cz": "Tvorba a spuštění Shoptet e-shopu na klíč se SEO nastavením",
        "desc_cz": "Kompletní spuštění Shoptet e-shopu připraveného na prodej i organický růst. Nastavení šablony, platebních bran a dopravy, struktury kategorií podle klíčových slov, SEO modulu, napojení na Heureku, Zboží.cz, Google Merchant Center a GA4.",
        "price_eur": "690.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-eshopov/",
        "url_cz": f"{BASE}/cz/sluzby/tvorba-eshopu/",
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
        "variant_dict_cz": {"platforma": "WooCommerce"},
        "variant_dict_en": {"platform": "WooCommerce"},
        "title": "Tvorba WooCommerce e-shopu na mieru bez mesačných poplatkov za prenájom",
        "desc": "Vlastný e-shop na WordPress a WooCommerce bez viazanosti na mesačný prenájom platformy. Čistá štruktúra kategórií, platobná brána, fakturácia, Product schéma, cache a príprava pre Google Shopping.",
        "title_cz": "Tvorba WooCommerce e-shopu na míru bez měsíčních poplatků za pronájem",
        "desc_cz": "Vlastní e-shop na WordPress a WooCommerce bez vázanosti na měsíční pronájem platformy. Čistá struktura kategorií, platební brána, fakturace, Product schéma, cache a příprava pro Google Shopping.",
        "price_eur": "990.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-eshopov/",
        "url_cz": f"{BASE}/cz/sluzby/tvorba-eshopu/",
        "category": "Business & Industrial > E-Commerce Development",
        "title_en": "Custom WooCommerce Online Store Development",
        "desc_en": "Full ownership e-commerce store built on WordPress and WooCommerce with zero platform lock-in. Includes payment gateways, clean category taxonomy, Product JSON-LD, speed tuning, and Merchant feed.",
        "price_usd": "1490.00 USD",
        "url_en": f"{BASE}/en/services/#eshop-build",
    },
    {
        "item_id": "NOKTO-ESHOP-MIGRATE-350",
        "title": "Migrácia e-shopu na Shoptet alebo WooCommerce vrátane 301 presmerovaní",
        "desc": "Bezpečný prenos produktov, kategórií, zákazníkov a URL štruktúry z inej platformy. Overenie HTTP stavov všetkých starých URL a presná 301 mapa (produkt na produkt, kategória na kategóriu), aby ste nestratili pozície v Google.",
        "title_cz": "Migrace e-shopu na Shoptet nebo WooCommerce včetně 301 přesměrování",
        "desc_cz": "Bezpečný přenos produktů, kategorií, zákazníků a URL struktury z jiné platformy. Ověření HTTP stavů všech starých URL a přesná 301 mapa (produkt na produkt, kategorie na kategorii), abyste neztratili pozice v Google a Seznamu.",
        "price_eur": "350.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-eshopov/",
        "url_cz": f"{BASE}/cz/sluzby/tvorba-eshopu/",
        "category": "Business & Industrial > E-Commerce Development",
        "title_en": "E-Commerce Store Migration with Verified 301 Redirect Mapping",
        "desc_en": "Safe store migration across Shopify, WooCommerce, or Shoptet preserving products, categories, and organic search equity via a verified 1:1 HTTP 301 redirect map.",
        "price_usd": "550.00 USD",
        "url_en": f"{BASE}/en/services/#eshop-build",
    },
    {
        "item_id": "NOKTO-ESHOP-CARE-220",
        "title": "Mesačná správa a rozvoj e-shopu: SEO, feedy, kategórie a konverzie",
        "desc": "Pravidelná mesačná starostlivosť o rast e-shopu: dopĺňanie kategórií a popisov, kontrola Google Merchant Center chýb, správa porovnávačov cien, úpravy konverznej cesty a mesačný vyhodnocovací hovor.",
        "title_cz": "Měsíční správa a rozvoj e-shopu: SEO, feedy, kategorie a konverze",
        "desc_cz": "Pravidelná měsíční péče o růst e-shopu: doplňování kategorií a popisků, kontrola chyb v Google Merchant Center, správa srovnávačů cen (Heureka, Zboží.cz), úpravy konverzní cesty a měsíční vyhodnocovací hovor.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/tvorba-eshopov/",
        "url_cz": f"{BASE}/cz/sluzby/tvorba-eshopu/",
        "category": "Business & Industrial > E-Commerce Services",
        "title_en": "Monthly E-Commerce Store Growth & Feed Management",
        "desc_en": "Dedicated monthly store management covering new category expansion, product feed health, Google Merchant Center error resolution, CRO tweaks, and revenue reporting.",
        "price_usd": "350.00 USD",
        "url_en": f"{BASE}/en/services/#eshop-build",
    },

    # 13. Analytics (GA4/GTM), CRO & AI Automation
    {
        "item_id": "NOKTO-GA4-GTM-190",
        "title": "Nastavenie Google Analytics 4, Google Tag Manager a merania konverzií",
        "desc": "Presné meranie formulárov, telefonátov, nákupov a tržieb v Google Analytics 4 cez Google Tag Manager vrátane Consent Mode v2 (cookie lišta) a prepojenia s Google Ads a Search Console.",
        "title_cz": "Nastavení Google Analytics 4, Google Tag Manager a měření konverzí",
        "desc_cz": "Přesné měření formulářů, telefonátů, nákupů a tržeb v Google Analytics 4 přes Google Tag Manager včetně Consent Mode v2 (cookie lišta) a propojení s Google Ads a Search Console.",
        "price_eur": "190.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/analytika-a-automatizacia/",
        "url_cz": f"{BASE}/cz/sluzby/analytika-a-automatizace/",
        "category": "Business & Industrial > Advertising & Marketing > Web Analytics",
        "title_en": "Google Analytics 4, GTM & E-Commerce Conversion Tracking Setup",
        "desc_en": "Accurate tracking of leads, phone clicks, checkouts, and revenue in GA4 via Google Tag Manager, including Consent Mode v2 compliance and Google Ads conversion import.",
        "price_usd": "290.00 USD",
        "url_en": f"{BASE}/en/services/#analytics",
    },
    {
        "item_id": "NOKTO-CRO-AUDIT-220",
        "title": "CRO a UX audit konverznej cesty webu alebo e-shopu",
        "desc": "Analýza dôvodov, prečo návštevníci odchádzajú bez objednávky alebo dopytu. Kontrola vstupných stránok, košíka, formulárov, mobilného používania a dát z GA4 a Microsoft Clarity s návrhom konkretnych zmien na zvýšenie konverzného pomeru.",
        "title_cz": "CRO a UX audit konverzní cesty webu nebo e-shopu",
        "desc_cz": "Analýza důvodů, proč návštěvníci odcházejí bez objednávky nebo poptávky. Kontrola vstupních stránek, košíku, formulářů, mobilního používání a dat z GA4 a Microsoft Clarity s návrhem konkrétních změn pro zvýšení konverzního poměru.",
        "price_eur": "220.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/analytika-a-automatizacia/",
        "url_cz": f"{BASE}/cz/sluzby/analytika-a-automatizace/",
        "category": "Business & Industrial > Advertising & Marketing > Conversion Optimization",
        "title_en": "Conversion Rate Optimization (CRO) & UX Funnel Audit",
        "desc_en": "Data-backed audit of your checkout, lead forms, and landing pages using GA4 funnels and session heatmaps to remove friction and lift conversion rate.",
        "price_usd": "340.00 USD",
        "url_en": f"{BASE}/en/services/#analytics",
    },
    {
        "item_id": "NOKTO-AI-AUTO-290",
        "title": "Firemná AI a marketingová automatizácia na mieru (n8n, Python, API)",
        "desc": "Automatizácia opakujúcich sa úloh vo firme a marketingu: generovanie a kontrola produktových popisov, prepojenie CRM, Google Sheets, e-mailingu a AI modelov cez n8n alebo vlastné Python skripty.",
        "title_cz": "Firemní AI a marketingová automatizace na míru (n8n, Python, API)",
        "desc_cz": "Automatizace opakujících se úkolů ve firmě a marketingu: generování a kontrola produktových popisků, propojení CRM, Google Sheets, e-mailingu a AI modelů přes n8n nebo vlastní Python skripty.",
        "price_eur": "290.00 EUR",
        "url_sk": f"{BASE}/sk/sluzby/analytika-a-automatizacia/",
        "url_cz": f"{BASE}/cz/sluzby/analytika-a-automatizace/",
        "category": "Business & Industrial > Software & Automation Services",
        "title_en": "Custom AI & Marketing Workflow Automation (n8n, Python, APIs)",
        "desc_en": "Bespoke workflow automation connecting your CMS, Google Sheets, CRM, email platform, and AI models via n8n and Python to eliminate repetitive marketing and catalog tasks.",
        "price_usd": "490.00 USD",
        "url_en": f"{BASE}/en/services/#analytics",
    },
]


def _build_record(item: dict, *, market: str = "sk") -> dict:
    """Convert one catalog entry into a strict OpenAI Product Feed row (sk | cz | us)."""
    if market == "us":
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
            "is_eligible_checkout": False,
            "product_category": item["category"],
            "seller_url": f"{BASE}/en/",
            "accepts_returns": False,
            "return_policy": f"{BASE}/en/terms/",
            "seller_privacy_policy": f"{BASE}/en/privacy/",
            "seller_tos": f"{BASE}/en/terms/",
            "offer_id": f"{item['item_id'].lower()}-us",
        }
        vdict = item.get("variant_dict_en")
        gid_suffix = "-US"
    elif market == "cz":
        rec = {
            "item_id": item["item_id"] + "-CZ",
            "title": item["title_cz"][:150],
            "description": item["desc_cz"][:5000],
            "url": item["url_cz"],
            "brand": BRAND,
            "seller_name": SELLER_NAME,
            "image_url": IMAGE_DEFAULT,
            "availability": "in_stock",
            "price": item["price_eur"],
            "target_countries": ["CZ"],
            "store_country": "CZ",
            "is_eligible_search": True,
            "is_eligible_checkout": False,
            "product_category": item["category"],
            "seller_url": f"{BASE}/cz/",
            "accepts_returns": False,
            "return_policy": f"{BASE}/cz/terms/",
            "seller_privacy_policy": f"{BASE}/cz/privacy/",
            "seller_tos": f"{BASE}/cz/terms/",
            "offer_id": f"{item['item_id'].lower()}-cz",
        }
        vdict = item.get("variant_dict_cz")
        gid_suffix = "-CZ"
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
            "is_eligible_checkout": False,
            "product_category": item["category"],
            "seller_url": f"{BASE}/",
            "accepts_returns": False,
            "return_policy": f"{BASE}/sk/terms/",
            "seller_privacy_policy": f"{BASE}/sk/privacy/",
            "seller_tos": f"{BASE}/sk/terms/",
            "offer_id": item["item_id"].lower(),
        }
        vdict = item.get("variant_dict")
        gid_suffix = ""

    if item.get("group_id") and vdict:
        rec["group_id"] = item["group_id"] + gid_suffix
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
    "is_eligible_search", "is_eligible_checkout", "accepts_returns", "return_policy",
    "seller_privacy_policy", "seller_tos", "target_countries", "store_country",
]


def validate_feed(records: list[dict]) -> None:
    """Validate every record against OpenAI Product Feed schema rules."""
    req = {"item_id", "title", "description", "url", "brand", "seller_name",
           "image_url", "availability", "price", "target_countries", "store_country"}
    seen_ids = set()
    seen_offers = set()
    group_combos: dict[str, set[tuple]] = {}
    group_keys: dict[str, tuple[str, ...]] = {}
    for r in records:
        missing = req - set(r.keys())
        assert not missing, f"Missing required fields {missing} on {r.get('item_id')}"
        assert r["item_id"] not in seen_ids, f"Duplicate item_id: {r['item_id']}"
        seen_ids.add(r["item_id"])
        assert r["offer_id"] not in seen_offers, f"Duplicate offer_id: {r['offer_id']}"
        seen_offers.add(r["offer_id"])
        assert len(r["title"]) <= 150, f"Title too long: {r['item_id']}"
        assert len(r["description"]) <= 5000, f"Description too long: {r['item_id']}"
        assert r["url"].startswith("https://"), f"Non-HTTPS URL: {r['url']}"
        assert r["image_url"].startswith("https://"), f"Non-HTTPS image_url: {r['image_url']}"
        assert r["availability"] in {"in_stock", "out_of_stock", "pre_order", "backorder", "unknown"}
        amt_str, cur = r["price"].split(" ")
        assert float(amt_str) > 0, f"Price must be positive: {r['price']}"
        assert len(cur) == 3 and cur.isupper(), f"Invalid currency: {cur}"
        if r.get("listing_has_variations"):
            gid = r["group_id"]
            assert gid != r["item_id"], f"group_id == item_id: {gid}"
            vd = r["variant_dict"]
            assert isinstance(vd, dict) and len(vd) > 0
            keys = tuple(sorted(vd.keys()))
            if gid in group_keys:
                assert group_keys[gid] == keys, f"Inconsistent variant keys in {gid}"
            else:
                group_keys[gid] = keys
            combo = tuple((k, vd[k]) for k in keys)
            group_combos.setdefault(gid, set())
            assert combo not in group_combos[gid], f"Duplicate variant combo in {gid}: {combo}"
            group_combos[gid].add(combo)


def write_feeds(repo_root: Path) -> None:
    feeds_dir = repo_root / "feeds"
    feeds_dir.mkdir(parents=True, exist_ok=True)

    for suffix, market in [("", "sk"), ("-cz", "cz"), ("-us", "us")]:
        records = [_build_record(item, market=market) for item in CATALOG]
        validate_feed(records)

        jsonl_path = feeds_dir / f"products{suffix}.jsonl"
        jsonl_lines = [json.dumps(r, ensure_ascii=False) for r in records]
        jsonl_path.write_text("\n".join(jsonl_lines) + "\n", encoding="utf-8")

        csv_path = feeds_dir / f"products{suffix}.csv"
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_FIELDS, lineterminator="\n")
            writer.writeheader()
            for r in records:
                row = {}
                for col in CSV_FIELDS:
                    val = r.get(col)
                    if val is None:
                        row[col] = ""
                    elif isinstance(val, bool):
                        row[col] = "true" if val else "false"
                    elif col == "target_countries" and isinstance(val, list):
                        row[col] = ",".join(str(x) for x in val)
                    elif isinstance(val, (dict, list)):
                        row[col] = json.dumps(val, ensure_ascii=False, separators=(",", ":"))
                    else:
                        row[col] = str(val)
                writer.writerow(row)
        print(f"  wrote feeds/products{suffix}.jsonl & .csv ({len(records)} items, validated OK)")


if __name__ == "__main__":
    write_feeds(Path(__file__).resolve().parent.parent)
