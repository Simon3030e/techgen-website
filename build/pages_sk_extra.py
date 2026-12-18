# -*- coding: utf-8 -*-
"""
Nokto Studio - Rozsirene SK sluzby a cennik podsluzieb.
Pokryva PPC / Google Ads, E-mail marketing, Tvorbu webov, Tvorbu e-shopov,
SEO copywriting, Analytiku GA4 / CRO / AI automatizaciu a ChatGPT Product Feed.
"""
from engine import (base, page_hero, cta_band, faq_block, faq_schema,
                    schema_service, related_block, ORG_SCHEMA, BASE)


def _subsvc_table(label: str, heading: str, sub: str, rows: list[tuple[str, str, str, str]]) -> str:
    """Render a sub-services pricing table (service, description, billing, price)."""
    trs = "".join(
        f"<tr><td><strong>{name}</strong></td><td>{desc}</td><td>{typ}</td><td><strong>{price}</strong></td></tr>"
        for name, desc, typ, price in rows
    )
    return f"""
<section class="section section-alt">
  <div class="container">
    <div class="section-head">
      <span class="section-label">{label}</span>
      <h2>{heading}</h2>
      <p class="section-subheading">{sub}</p>
    </div>
    <table class="metric-table">
      <tr><th>Podslužba / balík</th><th>Čo presne obsahuje</th><th>Forma</th><th>Cena</th></tr>
      {trs}
    </table>
  </div>
</section>"""


def _extra_service_page(*, slug: str, title: str, desc: str, label: str, h1: str,
                        intro: str, for_who: list[str], deliverables: list[str],
                        sub_rows: list[tuple[str, str, str, str]], sub_heading: str,
                        faq: list[tuple[str, str]], svc_name: str,
                        rate_headline: str, rate_small: str, rate_text: str,
                        time_estimate: str,
                        related_articles: list[tuple[str, str]] | None = None,
                        related_services: list[tuple[str, str]] | None = None,
                        extra_html: str = "") -> tuple[str, str]:
    from pages_sk import process_section
    url = BASE + f"/sk/sluzby/{slug}/"
    who = "".join(f"<li>{w}</li>" for w in for_who)
    deliv = "".join(f'<li><span class="check">✓</span><span>{d}</span></li>' for d in deliverables)
    sub_table = _subsvc_table(
        "Podslužby a cenník",
        sub_heading,
        "Transparentné ceny bez viazanosti. Vyberiete si presne ten rozsah, ktorý váš biznis potrebuje.",
        sub_rows,
    )
    body = f"""
{page_hero(label, h1, intro, [("Domov", "/"), ("Služby", "/sk/sluzby/"), (label.replace("Služba · ", ""), None)])}

<section class="section">
  <div class="container">
    <div class="grid-2" style="align-items:start;">
      <div class="prose">
        <h2>Pre koho je táto služba?</h2>
        <ul>{who}</ul>
      </div>
      <div class="card">
        <span class="section-label">Čo dodávam</span>
        <ul class="deliv-list">{deliv}</ul>
      </div>
    </div>
  </div>
</section>

{sub_table}

{extra_html}

{process_section("Ako pobeží spolupráca")}

<section class="section section-alt">
  <div class="container">
    <div class="rate-band">
      <div>
        <div class="rate-big">{rate_headline} <small>{rate_small}</small></div>
        <p style="margin-top:8px; max-width:560px;">{rate_text} Časový odhad: {time_estimate}.</p>
      </div>
      <div class="hero-ctas">
        <a href="/sk/kontakt/" class="btn btn-primary btn-lg">Nezáväzná ponuka</a>
        <a href="/sk/cennik/" class="btn btn-outline btn-lg">Celý cenník</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head"><span class="section-label">FAQ</span><h2>Časté otázky</h2></div>
    {faq_block(faq)}
  </div>
</section>

{related_block("sk", related_articles, related_services)}

<section class="section" style="padding-top:0;">
  <div class="container">
    {cta_band("Chcete presný odhad pre váš projekt?", "Bezplatná úvodná konzultácia a rýchly audit súčasného stavu. Žiadne záväzky.", "sk")}
  </div>
</section>
"""
    extra = schema_service(svc_name, desc, url) + faq_schema(faq, url)
    html = base(market="sk", path=f"sluzby/{slug}/", title=title, desc=desc,
                canonical=url, body=body, prefix="../../../", extra_head=ORG_SCHEMA + extra)
    return (f"sk/sluzby/{slug}/index.html", html)


# ---------------------------------------------------------------- FULL CENNIK TABLES

SK_PRICING_CATEGORIES = [
    ("SEO a AI viditeľnosť (mesačné a jednorazové služby)", [
        ("Mesačný SEO & GEO retainer Základ", "Technické SEO, on-page opravy, Google Firemný Profil, GEO v ChatGPT, meranie AI citácií", "Mesačne", "180 EUR", "/sk/sluzby/seo-optimalizacia/"),
        ("Mesačný SEO & GEO retainer Rast", "Všetko zo Základu + nové obsahové stránky, linkbuilding, interné prelinkovanie, AI optimalizácia", "Mesačne", "220 EUR", "/sk/sluzby/seo-optimalizacia/"),
        ("Mesačný SEO & GEO retainer Autorita", "Expanzia tém na mieru, budovanie entít, aktívne PR a linkbuilding, prioritná komunikácia", "Mesačne", "290 EUR", "/sk/sluzby/seo-optimalizacia/"),
        ("Technické SEO a oprava indexácie", "Kanonizácia, chyby 404, 301 reťaze, sitemap.xml, robots.txt a JSON-LD schéma", "Jednorazovo", "180 EUR", "/sk/sluzby/seo-optimalizacia/"),
        ("SEO migrácia webu a 301 mapa", "Kompletný prenos pri redizajne alebo zmene domény bez straty pozícií v Google", "Jednorazovo", "220 EUR", "/sk/sluzby/seo-optimalizacia/"),
        ("Technické SEO a zrýchlenie WordPress", "Core Web Vitals (LCP pod 2,5 s), cache, WebP, prečistenie pluginov, Rank Math / Yoast", "Jednorazovo", "190 EUR", "/sk/sluzby/seo-pre-wordpress/"),
        ("GEO optimalizácia pre AI vyhľadávače", "Optimalizácia entít, priamych odpovedí a citácií pre ChatGPT, Gemini a Google AI Overviews", "Mesačne", "180 EUR", "/sk/sluzby/seo-pre-ai-vyhladavace/"),
        ("Audit AI viditeľnosti značky", "Zmeranie Share of Voice a citácií v ChatGPT, Perplexity, Gemini a Google AI Overviews", "Jednorazovo", "140 EUR", "/sk/sluzby/seo-pre-ai-vyhladavace/"),
        ("ChatGPT Product Feed (OpenAI Business Hub)", "Kompletný validovaný JSONL a CSV katalóg pre ChatGPT Shopping a browser access", "Jednorazovo", "240 EUR", "/sk/sluzby/seo-pre-ai-vyhladavace/"),
        ("Implementácia llms.txt a AI crawlerov", "Príprava llms.txt, robots.txt pre GPTBot / OAI-SearchBot a základné prepojenia", "Jednorazovo", "90 EUR", "/sk/sluzby/seo-pre-ai-vyhladavace/"),
    ]),
    ("Audity, analýzy kľúčových slov a lokálne SEO", [
        ("Vstupný SEO audit webu", "10 najväčších problémov a príležitostí na 1 strane do 3 pracovných dní + 30 min hovor", "Jednorazovo", "0 EUR (zdarma)", "/sk/sluzby/seo-audit/"),
        ("Detailný 40-bodový SEO audit webu", "Technika, obsah, 30 až 100 kľúčových slov z Marketing Minera, 3 konkurenti a akčný plán", "Jednorazovo", "180 EUR", "/sk/sluzby/seo-audit/"),
        ("Detailný SEO audit e-shopu", "Audit filtrov, duplicitných URL, kategórií, Product schémy a Google Merchant feedu", "Jednorazovo", "240 EUR", "/sk/sluzby/seo-audit/"),
        ("Analýza kľúčových slov (AKW)", "3-vrstvový prieskum (MM + autocomplete + fan-out), klastre bez kanibalizácie a URL mapa", "Jednorazovo", "220 EUR", "/sk/sluzby/seo-audit/"),
        ("Konkurenčná a obsahová gap analýza", "Rozbor 3 konkurentov a zoznam chýbajúcich tém, na ktorých konkurencia zarába", "Jednorazovo", "180 EUR", "/sk/sluzby/seo-audit/"),
        ("Nastavenie Google Firemného Profilu", "Vyčistenie a optimalizácia GBP, kategórie, služby, Q&A a QR/SMS systém na recenzie", "Jednorazovo", "150 EUR", "/sk/sluzby/lodalne-seo/"),
        ("Mesačné lokálne SEO a Google Mapy", "Pravidelná správa Google profilu, lokálne citácie, odpovede na recenzie a lokálne texty", "Mesačne", "180 EUR", "/sk/sluzby/lodalne-seo/"),
        ("Lokálne SEO pre viacero miest (SK/CZ)", "Lokálne servisné stránky pre mestá (Bratislava, Košice, Žilina, Praha, Brno) bez duplicity", "Jednorazovo / mes", "220 EUR", "/sk/sluzby/lodalne-seo/"),
        ("SEO / PPC / e-shop konzultácia 1:1", "60-minútový online hovor nad vaším webom, GSC, Google Ads alebo druhý názor", "Jednorazovo", "60 EUR", "/sk/kontakt/"),
    ]),
    ("Google Ads a PPC optimalizácia", [
        ("Nastavenie a spustenie Google Ads kampaní", "Štruktúra účtu, Search, Shopping a Performance Max, vylučujúce slová, texty a meranie konverzií", "Jednorazovo", "220 EUR", "/sk/sluzby/ppc-reklama/"),
        ("Mesačná správa a PPC optimalizácia", "Znižovanie CPA, zvyšovanie ROAS, týždenné čistenie hľadaných výrazov, A/B testy reklám", "Mesačne", "180 EUR", "/sk/sluzby/ppc-reklama/"),
        ("Google Shopping a PMax pre e-shopy", "Segmentácia produktov podľa marže, optimalizácia Merchant Center a riadenie PNO", "Mesačne", "220 EUR", "/sk/sluzby/ppc-reklama/"),
        ("Hĺbkový PPC audit Google Ads účtu", "Odhalenie zbytočne minutého rozpočtu, oprava konverzií a rýchle kroky na zníženie PNO", "Jednorazovo", "140 EUR", "/sk/sluzby/ppc-reklama/"),
    ]),
    ("E-mail marketing a automatizácia", [
        ("Nastavenie Ecomail / SmartEmailing / Klaviyo", "Prepojenie s e-shopom, import a segmentácia kontaktov, šablóny, SPF/DKIM/DMARC a prvé toky", "Jednorazovo", "250 EUR", "/sk/sluzby/email-marketing/"),
        ("E-mailové automatizácie pre e-shopy", "Opustený košík, welcome séria, poďakovanie po nákupe, cross-sell a reaktivácia (win-back)", "Jednorazovo", "190 EUR", "/sk/sluzby/email-marketing/"),
        ("Mesačná správa newsletterov a A/B testy", "Tvorba a rozosielka predajných aj obsahových kampaní, segmentácia a vyhodnotenie tržieb", "Mesačne", "180 EUR", "/sk/sluzby/email-marketing/"),
        ("Audit doručiteľnosti (SPF, DKIM, DMARC)", "Technické nastavenie DNS záznamov a hygiena databázy, aby e-maily nepadali do spamu", "Jednorazovo", "120 EUR", "/sk/sluzby/email-marketing/"),
    ]),
    ("Tvorba webov, e-shopov a produktové feedy", [
        ("Prezentačný firemný web na mieru", "Rýchly responzívny web s technickým SEO, Core Web Vitals v zelenom, formulárom a schémou", "Jednorazovo", "od 590 EUR", "/sk/sluzby/tvorba-webov/"),
        ("WordPress firemný web na kľúč", "Web na WordPresse s jednoduchou správou, Rank Math SEO, cache, WebP a GA4 analytikou", "Jednorazovo", "od 690 EUR", "/sk/sluzby/tvorba-webov/"),
        ("Konverzná landing page (predajná stránka)", "Pristávacia stránka pre Google Ads alebo SEO kampaň s jasnou ponukou, FAQ a meraním", "Jednorazovo", "290 EUR", "/sk/sluzby/tvorba-webov/"),
        ("Redizajn webu so zachovaním SEO", "Modernizácia dizajnu, zrýchlenie a 301 presmerovania bez poklesu návštevnosti z Google", "Jednorazovo", "od 490 EUR", "/sk/sluzby/tvorba-webov/"),
        ("Mesačná technická správa a zálohy webu", "Aktualizácie, externé zálohy, 24/7 monitoring dostupnosti a 1 hodina úprav mesačne", "Mesačne", "79 EUR", "/sk/sluzby/tvorba-webov/"),
        ("Spustenie Shoptet e-shopu na kľúč", "Šablóna, platby, doprava, kategórie podľa KWs, SEO modul, Heureka, Merchant Center a GA4", "Jednorazovo", "od 690 EUR", "/sk/sluzby/tvorba-eshopov/"),
        ("Tvorba WooCommerce e-shopu na mieru", "Vlastný WordPress + WooCommerce e-shop bez mesačných poplatkov za prenájom platformy", "Jednorazovo", "od 990 EUR", "/sk/sluzby/tvorba-eshopov/"),
        ("Migrácia e-shopu + 301 mapa presmerovaní", "Prenos dát a overená 301 mapa 1:1 (produkt na produkt, kategória na kategóriu)", "Jednorazovo", "od 350 EUR", "/sk/sluzby/tvorba-eshopov/"),
        ("Optimalizácia XML feedov (Merchant, Heureka)", "Oprava zamietnutých produktov, GTIN/MPN, názvy a atribúty pre Shopping a porovnávače", "Jednorazovo", "190 EUR", "/sk/sluzby/seo-pre-eshopy/"),
        ("Mesačná správa a rozvoj e-shopu", "Kategórie, feedy, Merchant Center chyby, konverzná optimalizácia a mesačný report", "Mesačne", "220 EUR", "/sk/sluzby/tvorba-eshopov/"),
    ]),
    ("SEO copywriting, linkbuilding, analytika GA4 a AI automatizácia", [
        ("Balík 4 odborných SEO článkov mesačne", "Články na overené KWs (1 200+ slov), 60-slovná priama odpoveď pre AI, tabuľky, čisté HTML", "Mesačne", "220 EUR", "/sk/sluzby/seo-copywriting/"),
        ("SEO texty pre 10 kategórií e-shopu", "Kategóriové popisy písané očami zákazníka bez marketingovej vaty s interným prelinkovaním", "Jednorazovo", "240 EUR", "/sk/sluzby/seo-copywriting/"),
        ("10-sekčné produktové popisy (20 produktov)", "Unikátne overené produktové texty pre kľúčové PDP namiesto copy-paste popisov výrobcu", "Jednorazovo", "220 EUR", "/sk/sluzby/seo-copywriting/"),
        ("Obsahová stratégia a publikačný plán (6 mes.)", "3-tabový Google Sheet: všetky KWs, klastre so zámermi a detailné H1/H2 osnovy", "Jednorazovo", "190 EUR", "/sk/sluzby/seo-copywriting/"),
        ("Bezpečný linkbuilding a digitálne PR", "Outreach na reálne SK/CZ médiá s návštevnosťou, cena médií transparentne bez prirážky", "Mesačne", "od 180 EUR", "/sk/sluzby/linkbuilding/"),
        ("Audit link profilu a Disavow toxických odkazov", "Kontrola spätných odkazov, identifikácia spamu a príprava Disavow súboru pre Google", "Jednorazovo", "150 EUR", "/sk/sluzby/linkbuilding/"),
        ("Nastavenie GA4, GTM a merania konverzií", "Presné meranie dopytov, objednávok, tržieb a Consent Mode v2 pre SEO aj Google Ads", "Jednorazovo", "190 EUR", "/sk/sluzby/analytika-a-automatizacia/"),
        ("CRO a UX audit konverznej cesty", "Odhalenie prekážok v košíku a formulároch cez dáta z GA4 a Clarity pre vyšší predaj", "Jednorazovo", "220 EUR", "/sk/sluzby/analytika-a-automatizacia/"),
        ("Firemná AI a marketingová automatizácia", "Automatizácia procesov, popisy katalógov, prepojenie CRM/Sheets cez n8n a Python", "Projektovo", "od 290 EUR", "/sk/sluzby/analytika-a-automatizacia/"),
    ]),
]


def render_full_pricing_catalog_sk() -> str:
    blocks = []
    for title, items in SK_PRICING_CATEGORIES:
        rows = "".join(
            f'<tr><td><strong><a href="{u}" style="color:var(--text);">{name}</a></strong></td>'
            f'<td>{desc}</td><td>{typ}</td><td><strong>{price}</strong></td></tr>'
            for name, desc, typ, price, u in items
        )
        blocks.append(f"""
    <h3 class="svc-subhead" style="margin:36px 0 14px;">{title}</h3>
    <table class="metric-table">
      <tr><th>Služba / balík</th><th>Rozsah a výstup</th><th>Typ</th><th>Cena</th></tr>
      {rows}
    </table>""")
    return f"""
<section class="section" id="kompletny-cennik">
  <div class="container">
    <div class="section-head">
      <span class="section-label">Kompletný katalóg</span>
      <h2>Cenník všetkých služieb a podslužieb</h2>
      <p class="section-subheading">Od mesačných SEO retainerov až po Google Ads PPC, e-mail marketing, tvorbu webov, e-shopov a ChatGPT Product Feed. Ceny sú konečné a bez skrytých poplatkov.</p>
    </div>
    {''.join(blocks)}
    <p style="margin-top:22px; font-size:0.9rem; color:var(--text-muted);">Strojovo čitateľný katalóg pre AI asistentov (OpenAI Commerce Product Feed): <a href="/feeds/products.jsonl" style="font-weight:700; color:var(--brand-primary-deep);">products.jsonl</a> · <a href="/feeds/products.csv" style="font-weight:700; color:var(--brand-primary-deep);">products.csv</a></p>
  </div>
</section>"""


# ---------------------------------------------------------------- 6 NEW SK SERVICE PAGES

def ppc_reklama() -> tuple[str, str]:
    extra = """
<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="section-label">SEO + PPC synergia</span>
      <h2>Prečo spájať Google Ads a SEO pod jednou strechou</h2>
      <p class="section-subheading">Keď dáta z Google Ads vidí ten istý človek, ktorý robí SEO, neplatíte dvakrát za tie isté objavy.</p>
    </div>
    <table class="metric-table">
      <tr><th>Situácia</th><th>Ako pomáha Google Ads (PPC)</th><th>Ako na to nadväzuje SEO</th></tr>
      <tr><td><strong>Okamžité objednávky</strong></td><td>Spustenie Search a Shopping kampaní do 5 dní</td><td>Postupné preberanie dopytov do organiky bez ceny za klik</td></tr>
      <tr><td><strong>Testovanie kľúčových slov</strong></td><td>Reálne konverzné dáta z vyhľadávacích dopytov</td><td>Tvorba SEO stránok presne na slová, ktoré preukázateľne predávajú</td></tr>
      <tr><td><strong>Znižovanie PNO e-shopu</strong></td><td>Optimalizácia Merchant feedu a maržových skupín</td><td>Zosilnenie kategórií a zvýšenie organickej marže</td></tr>
    </table>
  </div>
</section>"""
    return _extra_service_page(
        slug="ppc-reklama",
        title="PPC reklama a Google Ads optimalizácia | Nokto Studio",
        desc="Správa a optimalizácia Google Ads, Google Shopping a Performance Max kampaní. Znižovanie ceny za konverziu, PPC audit a transparentné vykazovanie od 180 EUR.",
        label="Služba · PPC a Google Ads",
        h1="PPC reklama a Google Ads optimalizácia, ktorá stráži zisk",
        intro="Google Ads prináša zákazníkov okamžite, no bez pravidelnej kontroly spaľuje rozpočet na nerelevantných klikoch. Nastavím a optimalizujem kampane vo vyhľadávaní, Google Shopping aj Performance Max s dôrazom na čistú návratnosť (ROAS / PNO) a presné meranie konverzií.",
        for_who=[
            "Platíte Google Ads, ale neviete presne, koľko zákaziek vám kampaň reálne prináša.",
            "Reklama sa zobrazuje na zbytočné dopyty a požiera rozpočet bez výsledku.",
            "Potrebujete okamžité dopyty alebo predaj na e-shope, kým SEO naberie plné tempo.",
            "Google Shopping vám odmieta produkty alebo kampane Performance Max nemajú jasnú maržovú segmentáciu.",
        ],
        deliverables=[
            "Vstupný PPC audit: kde dnes zbytočne strácate peniaze a ktoré kampane zarábajú.",
            "Štruktúra kampaní (Search, Shopping, PMax, Remarketing) bez miešania rôznych zámerov.",
            "Presné meranie konverzií cez Google Analytics 4 a Google Tag Manager.",
            "Týždenné čistenie hľadaných výrazov a rozširovanie vylučujúcich kľúčových slov.",
            "Optimalizácia produktového feedu v Google Merchant Center pre vyššie CTR.",
            "Mesačný report s reálnym PNO, CPA a návrhom krokov na ďalší mesiac.",
        ],
        sub_rows=[
            ("Hĺbkový PPC audit Google Ads účtu", "Kontrola nastavení, hľadaných výrazov, konverzií a zoznam okamžitých úspor", "Jednorazovo", "140 EUR"),
            ("Nastavenie a spustenie Google Ads kampaní", "Kompletné založenie Search, Shopping alebo PMax kampaní vrátane GTM/GA4 merania", "Jednorazovo", "220 EUR"),
            ("Mesačná správa a PPC optimalizácia", "Týždenná správa rozpočtu, vylučujúce slová, A/B testy reklám a reporting", "Mesačne", "180 EUR"),
            ("Google Shopping a PMax pre e-shopy", "Správa nákupných kampaní, maržové štítky a optimalizácia Merchant feedu", "Mesačne", "220 EUR"),
        ],
        sub_heading="PPC služby a cenník správy Google Ads",
        faq=[
            ("Koľko stojí správa Google Ads a koľko potrebujem na kredit?",
             "Práca na mesačnej správe a optimalizácii Google Ads začína na 180 EUR mesačne (pre e-shopy so Shoppingom a PMax 220 EUR). Samotný reklamný kredit platíte priamo spoločnosti Google bez akýchkoľvek prirážok z mojej strany."),
            ("Aký je rozdiel medzi SEO a PPC reklamou?",
             "PPC reklama funguje hneď po spustení, no platíte za každý klik. SEO buduje trvalú pozíciu zadarmo. Najlepšie funguje kombinácia: Google Ads prináša dáta o konverzných slovách a okamžité tržby, SEO postupne znižuje vašu závislosť na platenom rozpočte."),
            ("Viete skontrolovať existujúci účet, ktorý mi spravuje iná agentúra?",
             "Áno. Hĺbkový PPC audit za 140 EUR odhalí presné miesta, kde účet zbytočne stráca peniaze, a dostanete konkrétny zoznam opráv."),
            ("Riešite aj reklamu v Google Shopping pre Shoptet a WooCommerce?",
             "Áno, vrátane úpravy XML feedu a opravy zamietnutých produktov v Google Merchant Center."),
        ],
        svc_name="PPC reklama a Google Ads optimalizácia",
        rate_headline="od 180 EUR",
        rate_small="mesačne za správu · kredit platíte priamo Googlu",
        rate_text="Jednorazový PPC audit od 140 EUR, nastavenie kampaní od 220 EUR.",
        time_estimate="Spustenie kampaní do 5 pracovných dní, následne týždenná optimalizácia",
        related_articles=[
            ("/sk/blog/kolko-stoji-seo/", "Koľko stojí SEO v roku 2026?"),
            ("/sk/blog/seo-pre-eshop/", "SEO pre e-shop: 9 nastavení, ktoré prinášajú objednávky"),
        ],
        related_services=[
            ("/sk/sluzby/seo-pre-eshopy/", "SEO pre e-shopy"),
            ("/sk/sluzby/analytika-a-automatizacia/", "GA4, GTM a meranie konverzií"),
            ("/sk/sluzby/tvorba-webov/", "Konverzné landing pages"),
        ],
        extra_html=extra,
    )


def email_marketing() -> tuple[str, str]:
    extra = """
<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="section-label">Automatizované toky</span>
      <h2>5 automatizácií, ktoré e-shopu zarábajú bez vašej práce</h2>
    </div>
    <table class="metric-table">
      <tr><th>Automatizácia (Flow)</th><th>Kedy sa spustí</th><th>Účel</th></tr>
      <tr><td><strong>Welcome séria</strong></td><td>Prihlásenie k odberu noviniek</td><td>Budovanie dôvery a prvá objednávka (so zľavou alebo darčekom)</td></tr>
      <tr><td><strong>Opustený košík</strong></td><td>1 až 24 hodín po nedokončení košíka</td><td>Záchrana rozrobených objednávok s nulovým nákladom na reklamu</td></tr>
      <tr><td><strong>Poďakovanie a recenzia</strong></td><td>7 až 14 dní po doručení</td><td>Získanie recenzie na Google / Heureku a odporúčanie doplnku</td></tr>
      <tr><td><strong>Cross-sell / Opakovaný nákup</strong></td><td>Podľa životnosti produktu (napr. 30 dní)</td><td>Zvýšenie celoživotnej hodnoty zákazníka (LTV)</td></tr>
      <tr><td><strong>Win-back (Reaktivácia)</strong></td><td>90+ dní bez aktivity</td><td>Oživenie spiacich zákazníkov a vyčistenie neaktívnych kontaktov</td></tr>
    </table>
  </div>
</section>"""
    return _extra_service_page(
        slug="email-marketing",
        title="E-mail marketing, Ecomail, SmartEmailing a Klaviyo | Nokto Studio",
        desc="Nastavenie a správa e-mail marketingu (Ecomail, SmartEmailing, Klaviyo). Automatizácie opusteného košíka, newslettre, SPF/DKIM/DMARC doručiteľnosť od 120 EUR.",
        label="Služba · E-mail marketing",
        h1="E-mail marketing a automatizácie, ktoré vracajú zákazníkov",
        intro="Nový zákazník z reklamy je najdrahší. E-mail marketing dokáže premeniť jednorazových kupujúcich na opakovaných zákazníkov takmer zadarmo. Nastavím Ecomail, SmartEmailing alebo Klaviyo, opravím doručiteľnosť do schránky (nie do spamu) a spustím automatizované sekvencie.",
        for_who=[
            "Máte databázu kontaktov alebo zákazníkov z e-shopu, ale nič im neposielate.",
            "Vaše newslettre padajú do spamu alebo hromadnej pošty kvôli chýbajúcim záznamom SPF/DKIM/DMARC.",
            "Chcete spustiť automatický opustený košík, welcome sériu a po-nákupnú komunikáciu.",
            "Používate Ecomail, SmartEmailing, Klaviyo alebo Mailchimp a potrebujete systém dotiahnuť do praxe.",
        ],
        deliverables=[
            "Technické nastavenie odosielacej domény: SPF, DKIM, DMARC a DMARC reporting.",
            "Prepojenie nástroja (Ecomail, SmartEmailing, Klaviyo) s vaším Shoptetom, WooCommerce alebo webom.",
            "Segmentácia databázy (noví kontakti, aktívni kupujúci, VIP, neaktívni).",
            "Návrh a nasadenie ziskových automatizácií (opustený košík, welcome, win-back).",
            "Pravidelné predajné a obsahové newslettre s A/B testovaním predmetov.",
            "Mesačné vyhodnotenie tržieb z e-mailingu a čistenie neaktívnych adries.",
        ],
        sub_rows=[
            ("Audit doručiteľnosti (SPF, DKIM, DMARC)", "Kontrola reputácie domény, DNS záznamy proti spamu a hygiena zoznamu", "Jednorazovo", "120 EUR"),
            ("Nastavenie Ecomail / SmartEmailing / Klaviyo", "Kompletné prepojenie s e-shopom, šablóny, segmenty a prvé automatizácie", "Jednorazovo", "250 EUR"),
            ("E-mailové automatizácie pre e-shopy", "Copywriting a spustenie flowov: opustený košík, welcome séria, win-back", "Jednorazovo", "190 EUR"),
            ("Mesačná správa e-mail marketingu", "Tvorba a odosielanie newsletterov, segmentácia, A/B testy a report tržieb", "Mesačne", "180 EUR"),
        ],
        sub_heading="Služby e-mail marketingu a ceny",
        faq=[
            ("Ktorý nástroj je najlepší: Ecomail, SmartEmailing alebo Klaviyo?",
             "Pre slovenské a české e-shopy na Shoptete odporúčam Ecomail alebo SmartEmailing kvôli natívnemu prepojeniu, lokálnej podpore a cene. Pre WooCommerce, Shopify alebo medzinárodné obchody je štandardom Klaviyo."),
            ("Prečo moje e-maily končia v spame?",
             "Najčastejšie chýba správny DKIM podpis, prísny SPF záznam alebo DMARC politika, ktoré Google a Yahoo vyžadujú. Pomáha aj odstránenie neaktívnych kontaktov, ktoré e-maily neotvárajú."),
            ("Máte skúsenosti aj s prepájaním na Shoptet?",
             "Áno, Ecomail aj SmartEmailing napájam na Shoptet vrátane prenosu opusteného košíka a produktových feedov do newsletterov."),
        ],
        svc_name="E-mail marketing a automatizácia",
        rate_headline="od 180 EUR",
        rate_small="mesačná správa · nastavenie od 250 EUR",
        rate_text="Audit doručiteľnosti za 120 EUR, automatizácie opusteného košíka za 190 EUR.",
        time_estimate="Nastavenie do 7 dní, automatizácie zarábajú nepretržite",
        related_articles=[
            ("/sk/blog/seo-pre-eshop/", "SEO pre e-shop: 9 nastavení, ktoré prinášajú objednávky"),
            ("/sk/blog/shoptet-seo-navod/", "Shoptet SEO návod: technické nastavenia"),
        ],
        related_services=[
            ("/sk/sluzby/tvorba-eshopov/", "Tvorba a správa e-shopov"),
            ("/sk/sluzby/ppc-reklama/", "Google Ads a PPC optimalizácia"),
        ],
        extra_html=extra,
    )


def tvorba_webov() -> tuple[str, str]:
    extra = """
<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="section-label">Technológie</span>
      <h2>Čistý HTML web vs. WordPress: čo sa vám oplatí viac</h2>
    </div>
    <table class="metric-table">
      <tr><th>Parameter</th><th>Čistý statický HTML web (od 590 EUR)</th><th>WordPress web na kľúč (od 690 EUR)</th></tr>
      <tr><td><strong>Rýchlosť načítania</strong></td><td>Extrémne rýchly (LCP pod 1 s, bez databázy)</td><td>Veľmi rýchly po optimalizácii (LCP pod 2,5 s)</td></tr>
      <tr><td><strong>Bezpečnosť a údržba</strong></td><td>Takmer nulové riziko napadnutia, žiadne pluginy</td><td>Vyžaduje pravidelné aktualizácie a zálohy</td></tr>
      <tr><td><strong>Úprava textov klientom</strong></td><td>Cez správu alebo rýchlu úpravu na požiadanie</td><td>Vlastná administrácia pre články a podstránky</td></tr>
      <tr><td><strong>SEO a AI pripravenosť</strong></td><td>Maximálna: čistý kód, JSON-LD, sitemap, llms.txt</td><td>Vynikajúca s jedným správnym pluginom (Rank Math)</td></tr>
    </table>
  </div>
</section>"""
    return _extra_service_page(
        slug="tvorba-webov",
        title="Tvorba webových stránok a landing pages s SEO | Nokto Studio",
        desc="Tvorba webových stránok, firemných webov na mieru, WordPress webov a landing pages s technickým SEO od prvého dňa. Rýchle weby od 290 EUR / 590 EUR.",
        label="Služba · Tvorba webov",
        h1="Tvorba webových stránok, ktoré sa nájdu v Google a predávajú",
        intro="Pekný web bez návštevníkov je len drahá vizitka. Staviam rýchle firemné weby, WordPress stránky a konverzné landing pages, kde je štruktúra navrhnutá podľa prieskumu kľúčových slov ešte pred prvým riadkom kódu. Žiadne pomalé šablóny, ktoré potom musíte prerábať.",
        for_who=[
            "Potrebujete nový firemný web, ktorý hneď od spustenia cieli na dopyty vašich zákazníkov.",
            "Váš súčasný web je zastaralý, pomalý na mobile a neprináša formuláre ani telefonáty.",
            "Plánujete PPC kampaň a potrebujete samostatnú konverznú landing page.",
            "Chcete moderný redizajn bez toho, aby ste stratili doterajšie pozície v Google.",
        ],
        deliverables=[
            "Návrh štruktúry webu a menu podľa reálnych kľúčových slov z Marketing Minera.",
            "Responzívny dizajn pre mobil aj desktop s dôrazom na čitateľnosť a konverzie.",
            "Core Web Vitals optimalizácia (rýchle načítanie, WebP obrázky, čistý kód).",
            "Kompletné základné SEO: titulky, H1/H2 štruktúra, canonical, sitemap.xml, JSON-LD schéma.",
            "Napojenie na Google Search Console, Google Analytics 4 (s GDPR cookie lištou) a formuláre.",
            "Pri redizajne kompletná 301 mapa presmerovaní zo starých URL.",
        ],
        sub_rows=[
            ("Konverzná landing page (predajná stránka)", "Jednostránkový alebo kampaňový web na mieru pre Google Ads alebo službu", "Jednorazovo", "290 EUR"),
            ("Prezentačný firemný web na mieru", "Rýchly responzívny web s technickým SEO, kontaktným formulárom a schémou", "Jednorazovo", "od 590 EUR"),
            ("WordPress firemný web na kľúč", "Web na WordPresse s administráciou, Rank Math SEO, cache, WebP a zálohami", "Jednorazovo", "od 690 EUR"),
            ("Redizajn webu so zachovaním SEO", "Modernizácia starého webu, zrychlenie a bezpečné 301 presmerovania", "Jednorazovo", "od 490 EUR"),
            ("Mesačná technická správa a zálohy webu", "Pravidelné aktualizácie, zálohovanie, monitoring dostupnosti a drobné úpravy", "Mesačne", "79 EUR"),
        ],
        sub_heading="Balíky tvorby a správy webových stránok",
        faq=[
            ("Koľko trvá tvorba novej webovej stránky?",
             "Konverzná landing page je hotová za 5 až 7 dní. Prezentačný firemný web alebo WordPress web na kľúč trvá zvyčajne 2 až 4 týždne podľa dodania podkladov."),
            ("Sú v cene tvorby webu aj texty?",
             "Základnú štruktúru a nadpisy navrhujem podľa prieskumu kľúčových slov. Kompletné napísanie textov zabezpečujem cez balíky SEO copywritingu alebo na základe vášho krátkeho rozhovoru."),
            ("Ako zabezpečíte, aby som pri redizajne nestratil pozície v Google?",
             "Pred spustením nového webu stiahnem zoznam všetkých existujúcich URL a pripravím presnú mapu 301 presmerovaní 1:1. Po spustení kontrolujem indexáciu v Google Search Console."),
        ],
        svc_name="Tvorba webových stránok",
        rate_headline="od 590 EUR",
        rate_small="firemný web · landing page 290 EUR",
        rate_text="WordPress web na kľúč od 690 EUR, redizajn od 490 EUR, správa 79 EUR/mes.",
        time_estimate="Dodanie za 1 až 4 týždne podľa rozsahu projektu",
        related_articles=[
            ("/sk/blog/seo-wordpress/", "SEO pre WordPress: 12 nastavení, ktoré treba spraviť"),
            ("/sk/blog/seo-optimalizacia-navod/", "SEO optimalizácia: kompletný návod 2026"),
        ],
        related_services=[
            ("/sk/sluzby/seo-pre-wordpress/", "SEO pre WordPress"),
            ("/sk/sluzby/seo-copywriting/", "SEO copywriting a texty"),
            ("/sk/sluzby/ppc-reklama/", "PPC a Google Ads"),
        ],
        extra_html=extra,
    )


def tvorba_eshopov() -> tuple[str, str]:
    extra = """
<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="section-label">Výber platformy</span>
      <h2>Shoptet vs. WooCommerce: čo vybrať pre váš e-shop</h2>
    </div>
    <table class="metric-table">
      <tr><th>Kritérium</th><th>Shoptet e-shop (od 690 EUR)</th><th>WooCommerce e-shop (od 990 EUR)</th></tr>
      <tr><td><strong>Rýchlosť spustenia</strong></td><td>Veľmi rýchla (hotová infraštruktúra, platby, doprava)</td><td>Vyššia príprava, no úplná kontrola nad dizajnom</td></tr>
      <tr><td><strong>Mesačné náklady</strong></td><td>Mesačný prenájom tarify Shoptet + doplnky</td><td>Len vlastný webhosting a doména (bez prenájmu)</td></tr>
      <tr><td><strong>SEO možnosti</strong></td><td>Veľmi dobré s modulom SEO a čistými kategóriami</td><td>Neobmedzené: plný Rank Math, vlastné URL, blog na WordPresse</td></tr>
      <tr><td><strong>Feedy a napojenia</strong></td><td>Heureka, Google Merchant, Zásielkovňa jedným klikom</td><td>Pluginy pre feedy a vlastný ChatGPT Product Feed</td></tr>
    </table>
  </div>
</section>"""
    return _extra_service_page(
        slug="tvorba-eshopov",
        title="Tvorba e-shopov na mieru: Shoptet a WooCommerce | Nokto Studio",
        desc="Tvorba a spustenie e-shopu na Shoptete alebo WooCommerce pripraveného na SEO, Google Shopping a ChatGPT nákupy. Od 690 EUR vrátane migrácie a feedov.",
        label="Služba · Tvorba e-shopov",
        h1="Tvorba e-shopov pripravených na objednávky z Google aj AI",
        intro="Väčšina nových e-shopov rieši dizajn a zabudne na štruktúru kategórií, parametre a feedy. Potom minú tisíce eur na reklamy, lebo ich Google nepozná. Spustím vám e-shop na Shoptete alebo WooCommerce s kategóriami podľa hľadanosti, čistými URL a napojenými produktovými feedmi.",
        for_who=[
            "Spúšťate nový e-shop a chcete mať od začiatku správne nastavené kategórie, platby, dopravu aj SEO.",
            "Chcete prejsť zo zastaraného riešenia na Shoptet alebo WooCommerce bez straty Google pozícií.",
            "Potrebujete nastaviť produktové feedy do Google Merchant Center, Heureky a ChatGPT Shopping.",
            "Hľadáte jedného človeka pre techniku, obsah aj dlhodobý rast e-shopu.",
        ],
        deliverables=[
            "Návrh stromu kategórií podľa reálneho vyhľadávania zákazníkov v Marketing Mineri.",
            "Kompletné nastavenie platformy (Shoptet alebo WooCommerce), šablóny a mobilného zobrazenia.",
            "Napojenie platobnej brány, dopravy (Packeta, kuriér) a automatickej fakturácie.",
            "Nastavenie SEO modulu / Rank Math, Product JSON-LD schémy a čistých kanonických URL.",
            "Generovanie a kontrola XML/JSONL produktových feedov (Google Merchant, Heureka, ChatGPT).",
            "Napojenie GA4 e-commerce merania tržieb a Google Search Console.",
        ],
        sub_rows=[
            ("Spustenie Shoptet e-shopu na kľúč", "Nastavenie šablóny, dopravy, platieb, kategórií, SEO modulu, Heureky a Merchantu", "Jednorazovo", "od 690 EUR"),
            ("Tvorba WooCommerce e-shopu na mieru", "Vlastný e-shop na WordPresse bez mesačného prenájmu, platby, schéma a rýchlosť", "Jednorazovo", "od 990 EUR"),
            ("Migrácia e-shopu + 301 presmerovania", "Prenos produktov, kategórií a overená 301 mapa zo starého e-shopu", "Jednorazovo", "od 350 EUR"),
            ("Optimalizácia XML/JSONL feedov", "Napojenie a oprava feedov pre Google Merchant Center, Heureku a ChatGPT Feed", "Jednorazovo", "190 EUR"),
            ("Mesačná správa a rozvoj e-shopu", "Priebežná optimalizácia kategórií, feedov, konverzií a vyhodnotenie tržieb", "Mesačne", "220 EUR"),
        ],
        sub_heading="Služby tvorby, migrácie a správy e-shopov",
        faq=[
            ("Aký je rozdiel, keď si dám e-shop postaviť u vás vs. v grafickom štúdiu?",
             "Grafické štúdio rieši farby a bannery. Ja staviam e-shop tak, aby mu rozumel Google, nákupní agenti (ChatGPT) a aby štruktúra kategórií od prvého dňa zachytávala dopyty zákazníkov."),
            ("Viete previesť existujúci e-shop bez straty návštevnosti?",
             "Áno. Pri migrácii spravím kompletný zoznam starých URL, overím ich stav a vytvorím 1:1 mapu presmerovaní (produkt na produkt, kategória na kategóriu)."),
            ("Nastavíte aj Google Merchant Center a ChatGPT Product Feed?",
             "Áno, feedy sú súčasťou spustenia alebo samostatný balík pre existujúce e-shopy."),
        ],
        svc_name="Tvorba a správa e-shopov",
        rate_headline="od 690 EUR",
        rate_small="Shoptet na kľúč · WooCommerce od 990 EUR",
        rate_text="Migrácia e-shopu od 350 EUR, feedy od 190 EUR, mesačná správa od 220 EUR.",
        time_estimate="Shoptet za 2 až 3 týždne, WooCommerce za 3 až 5 týždňov",
        related_articles=[
            ("/sk/blog/shoptet-seo-navod/", "Shoptet SEO návod: technické nastavenia"),
            ("/sk/blog/seo-pre-eshop/", "SEO pre e-shop: 9 nastavení, ktoré prinášajú objednávky"),
        ],
        related_services=[
            ("/sk/sluzby/seo-pre-eshopy/", "SEO pre e-shopy"),
            ("/sk/sluzby/email-marketing/", "E-mail marketing pre e-shopy"),
            ("/sk/sluzby/ppc-reklama/", "Google Shopping a PPC"),
        ],
        extra_html=extra,
    )


def seo_copywriting() -> tuple[str, str]:
    return _extra_service_page(
        slug="seo-copywriting",
        title="SEO copywriting, články a popisy pre e-shopy | Nokto Studio",
        desc="SEO copywriting bez marketingovej vaty: odborné SEO články, texty kategórií a 10-sekčné produktové popisy pre Google aj AI vyhľadávače od 190 EUR.",
        label="Služba · SEO copywriting",
        h1="SEO copywriting a obsah, ktorý Google cituje a ľudia čítajú",
        intro="Generické AI texty bez reálnych faktov dnes v Google nefungujú. Píšem a dodávam odborné články, texty kategórií a produktové popisy postavené na prieskume kľúčových slov, overených faktoch a priamych odpovediach pre ChatGPT a Google AI Overviews.",
        for_who=[
            "Na vašom e-shope máte skopírované popisy od výrobcu alebo prázdne kategórie bez textu.",
            "Chcete budovať blog, ktorý reálne privádza zákazníkov a odpovedá na ich nákupné otázky.",
            "Potrebujete texty, ktoré sú pripravené pre Google AI Mode (tabuľky, odrážky, čisté HTML bez inline CSS).",
            "Nemáte čas pripravovať osnovy a skúmať, čo presne ľudia hľadajú.",
        ],
        deliverables=[
            "Prieskum kľúčových slov a query fan-out pre každú tému a sekciu textu.",
            "40 až 60-slovná priama odpoveď v úvode pre maximálnu šancu na AI citáciu.",
            "Overenie všetkých technických parametrov a tvrdení proti primárnym zdrojom.",
            "Štruktúrované porovnávacie tabuľky, zoznamy a praktické FAQ na konci stránky.",
            "Čisté sémantické HTML bez inline CSS pripravené priamo na vloženie do CMS / Shoptetu.",
            "Návrh interného prelinkovania na súvisiace služby, kategórie a produkty.",
        ],
        sub_rows=[
            ("Obsahová stratégia a publikačný plán (6 mes.)", "3-tabový Google Sheet: KWs, klastre so zámermi a H1/H2 osnovy na 6 mesiacov", "Jednorazovo", "190 EUR"),
            ("Balík 4 odborných SEO článkov mesačne", "4 články (1 200+ slov) s MM kľúčovými slovami, tabuľkami a AI formátom", "Mesačne", "220 EUR"),
            ("SEO texty pre 10 kategórií e-shopu", "Odborné kategóriové popisy písané očami zákazníka s prelinkovaním", "Jednorazovo", "240 EUR"),
            ("10-sekčné produktové popisy (20 produktov)", "Unikátne overené PDP texty, parametre, výhody a FAQ pre kľúčové produkty", "Jednorazovo", "220 EUR"),
        ],
        sub_heading="Balíky SEO copywritingu a tvorby obsahu",
        faq=[
            ("Píšete texty aj v češtine alebo angličtine?",
             "Áno. Primárne píšem v slovenčine a češtine vrátane lokálnej terminológie a prieskumu kľúčových slov pre daný trh."),
            ("Dodávate texty priamo v HTML alebo v Google Docs?",
             "Štandardne v Google Docs s dvomi záložkami (Tab 1 formátovaný text na kontrolu, Tab 2 čisté sémantické HTML bez inline CSS na okamžité vloženie do Shoptetu či WordPressu)."),
            ("Koľko textu potrebuje kategória e-shopu?",
             "Optimálne 300 až 600 slov rozdelených na stručný úvod s hlavným prínosom nad produktmi a praktického sprievodcu výberom pod produktmi."),
        ],
        svc_name="SEO copywriting a obsahový marketing",
        rate_headline="od 190 EUR",
        rate_small="obsahový plán · 4 články 220 EUR/mes",
        rate_text="10 kategórií e-shopu za 240 EUR, 20 produktových popisov za 220 EUR.",
        time_estimate="Dodanie do 7 až 14 dní od schválenia tém",
        related_articles=[
            ("/sk/blog/seo-optimalizacia-navod/", "SEO optimalizácia: kompletný návod 2026"),
            ("/sk/blog/ai-vyhladavanie-overviews/", "AI vyhľadávanie a Google AI Overviews"),
        ],
        related_services=[
            ("/sk/sluzby/seo-pre-eshopy/", "SEO pre e-shopy"),
            ("/sk/sluzby/seo-pre-ai-vyhladavace/", "SEO pre AI vyhľadávače"),
        ],
    )


def analytika_automatizacia() -> tuple[str, str]:
    return _extra_service_page(
        slug="analytika-a-automatizacia",
        title="GA4 analytika, CRO audit a AI automatizácia | Nokto Studio",
        desc="Nastavenie Google Analytics 4 (GA4), Google Tag Manager, CRO/UX audit konverzií, ChatGPT Product Feed a firemná AI automatizácia (n8n, Python) od 190 EUR.",
        label="Služba · Analytika, CRO a AI",
        h1="Analytika GA4, konverzná optimalizácia (CRO) a AI automatizácia",
        intro="Bez presných dát len hádate. Nastavím Google Analytics 4 a Tag Manager tak, aby ste videli reálne objednávky a dopyty z každého kanála, odhalím brzdy v konverznom procese (CRO) a zautomatizujem opakujúcu sa marketingovú či katalógovú prácu.",
        for_who=[
            "Máte Google Analytics 4, ale nemeria vám odoslané formuláre, kliky na telefón alebo e-shop tržby.",
            "Na web chodí návštevnosť z Google alebo reklám, no ľudia nedokončia objednávku ani dopyt.",
            "Chcete pripraviť svoj katalóg do ChatGPT Shopping cez oficiálny OpenAI Product Feed.",
            "Strácate hodiny manuálnym kopírovaním dát medzi e-shopom, Google Sheets, CRM a AI nástrojmi.",
        ],
        deliverables=[
            "Kompletné nastavenie Google Tag Manager a Google Analytics 4 vrátane e-commerce udalostí.",
            "Implementácia Consent Mode v2 v súlade s GDPR cookie lištou.",
            "Hĺbkový CRO a UX audit vstupných stránok, formulárov a nákupného košíka.",
            "Príprava a validácia ChatGPT Product Feedu (JSONL / CSV) podľa OpenAI Commerce schémy.",
            "Návrh a nasadenie AI automatizácií (n8n, Python, API prepojenia, automatický reporting).",
        ],
        sub_rows=[
            ("Nastavenie GA4, GTM a merania konverzií", "Meranie dopytov, telefonátov, tržieb, Consent Mode v2 a prepojenie s Google Ads", "Jednorazovo", "190 EUR"),
            ("CRO a UX audit konverznej cesty", "Analýza poklesov v lieviku, Clarity nahrávky a konkrétne úpravy pre viac objednávok", "Jednorazovo", "220 EUR"),
            ("ChatGPT Product Feed a Business Hub", "Validovaný JSONL a CSV katalóg produktov alebo služieb pre ChatGPT discovery", "Jednorazovo", "240 EUR"),
            ("Firemná AI a marketingová automatizácia", "Automatizácia katalógov, reportov a workflowov cez n8n, Python a AI API", "Projektovo", "od 290 EUR"),
        ],
        sub_heading="Služby analytiky, CRO a automatizácie",
        faq=[
            ("Prečo moje GA4 ukazuje menej konverzií než reálne príde v e-shope?",
             "Najčastejšie chýba správne odosielanie udalosti purchase s hodnotou objednávky, alebo nie je nastavený Google Consent Mode v2, kvôli čomu sa meranie pri odmietnutí cookies vôbec nespustí."),
            ("Čo konkrétne je ChatGPT Product Feed?",
             "Je to štruktúrovaný JSONL alebo CSV katalóg vašich produktov či služieb podľa oficiálnej špecifikácie OpenAI Commerce. Umožňuje nahrať ponuku do ChatGPT Business Hub, aby ju ChatGPT vedel presne odporúčať s cenou a odkazom."),
            ("Aké úlohy sa dajú v marketingu zautomatizovať?",
             "Napríklad generovanie a kontrola produktových popisov, pravidelný zber dát z Search Console a Marketing Minera do reportov, automatické spracovanie dopytov či synchronizácia Google Sheets."),
        ],
        svc_name="GA4 analytika, CRO a AI automatizácia",
        rate_headline="od 190 EUR",
        rate_small="GA4 nastavenie · CRO audit 220 EUR · AI feed 240 EUR",
        rate_text="Firemné automatizácie na mieru od 290 EUR podľa náročnosti prepojení.",
        time_estimate="GA4 a feedy do 5 pracovných dní, automatizácie do 2 týždňov",
        related_articles=[
            ("/sk/blog/ai-vyhladavanie-overviews/", "AI vyhľadávanie a Google AI Overviews"),
            ("/sk/blog/seo-audit-co-to-je/", "SEO audit: čo to je, čo stojí a ako prebieha"),
        ],
        related_services=[
            ("/sk/sluzby/seo-pre-ai-vyhladavace/", "SEO pre AI vyhľadávače"),
            ("/sk/sluzby/ppc-reklama/", "PPC a Google Ads"),
        ],
    )
