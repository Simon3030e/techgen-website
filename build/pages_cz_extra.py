# -*- coding: utf-8 -*-
"""
Nokto Studio - Rozsirene CZ sluzby a cenik podsluzeb.
Pokryva PPC / Google Ads, E-mail marketing, Tvorbu webu, Tvorbu e-shopu,
SEO copywriting, Analytiku GA4 / CRO / AI automatizaci a ChatGPT Product Feed.
"""
from engine import (base, page_hero, cta_band, faq_block, faq_schema,
                    schema_service, related_block, ORG_SCHEMA_CZ, BASE, gicon)


def _cz_subsvc_table(label: str, heading: str, sub: str, rows: list[tuple[str, str, str, str]]) -> str:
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
      <tr><th>Podslužba / balíček</th><th>Co přesně obsahuje</th><th>Forma</th><th>Cena</th></tr>
      {trs}
    </table>
  </div>
</section>"""


def _cz_extra_service_page(*, slug: str, title: str, desc: str, label: str, h1: str,
                           intro: str, for_who: list[str], deliverables: list[str],
                           sub_rows: list[tuple[str, str, str, str]], sub_heading: str,
                           faq: list[tuple[str, str]], svc_name: str,
                           rate_headline: str, rate_small: str, rate_text: str,
                           time_estimate: str,
                           related_articles: list[tuple[str, str]] | None = None,
                           related_services: list[tuple[str, str]] | None = None,
                           extra_html: str = "") -> tuple[str, str]:
    from pages_cz import cz_process_section
    url = BASE + f"/cz/sluzby/{slug}/"
    who = "".join(f"<li>{w}</li>" for w in for_who)
    deliv = "".join(f'<li><span class="check">✓</span><span>{d}</span></li>' for d in deliverables)
    sub_table = _cz_subsvc_table(
        "Podslužby a ceník",
        sub_heading,
        "Transparentní ceny bez závazků. Vyberete si přesně ten rozsah, který váš byznys potřebuje.",
        sub_rows,
    )
    body = f"""
{page_hero(label, h1, intro, [("Domů", "/cz/"), ("Služby", "/cz/sluzby/"), (label.replace("Služba · ", ""), None)])}

<section class="section">
  <div class="container">
    <div class="grid-2" style="align-items:start;">
      <div class="prose">
        <h2>Pro koho je tato služba?</h2>
        <ul>{who}</ul>
      </div>
      <div class="card">
        <span class="section-label">Co dodávám</span>
        <ul class="deliv-list">{deliv}</ul>
      </div>
    </div>
  </div>
</section>

{sub_table}

{extra_html}

{cz_process_section("Jak bude probíhat spolupráce")}

<section class="section section-alt">
  <div class="container">
    <div class="rate-band">
      <div>
        <div class="rate-big">{rate_headline} <small>{rate_small}</small></div>
        <p style="margin-top:8px; max-width:560px;">{rate_text} Časový odhad: {time_estimate}.</p>
      </div>
      <div class="hero-ctas">
        <a href="/cz/kontakt/" class="btn btn-primary btn-lg">Nezávazná nabídka</a>
        <a href="/cz/cenik/" class="btn btn-outline btn-lg">Celý ceník</a>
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

{related_block("cz", related_articles, related_services)}

<section class="section" style="padding-top:0;">
  <div class="container">
    {cta_band("Chcete přesný odhad pro váš projekt?", "Bezplatná úvodní konzultace a rychlý audit současného stavu. Žádné závazky.", "cz")}
  </div>
</section>
"""
    extra = schema_service(svc_name, desc, url) + faq_schema(faq, url)
    html = base(market="cz", path=f"sluzby/{slug}/", title=title, desc=desc,
                canonical=url, body=body, prefix="../../../", extra_head=ORG_SCHEMA_CZ + extra)
    return (f"cz/sluzby/{slug}/index.html", html)


CZ_PRICING_CATEGORIES = [
    ("SEO a AI viditelnost (měsíční a jednorázové služby)", [
        ("Měsíční SEO & GEO retainer Základ", "Technické SEO, on-page opravy, Firemní profil Google, GEO v ChatGPT, měření AI citací", "Měsíčně", "180 EUR", "/cz/sluzby/seo-optimalizace/"),
        ("Měsíční SEO & GEO retainer Růst", "Vše ze Základu + nové obsahové stránky, linkbuilding, interní prolinkování, AI optimalizace", "Měsíčně", "220 EUR", "/cz/sluzby/seo-optimalizace/"),
        ("Měsíční SEO & GEO retainer Autorita", "Expanze témat na míru, budování entit, aktivní PR a linkbuilding, prioritní komunikace", "Měsíčně", "290 EUR", "/cz/sluzby/seo-optimalizace/"),
        ("Technické SEO a oprava indexace", "Kanonizace, chyby 404, 301 řetězce, sitemap.xml, robots.txt a JSON-LD schéma", "Jednorázově", "180 EUR", "/cz/sluzby/seo-optimalizace/"),
        ("SEO migrace webu a 301 mapa", "Kompletní přenos při redesignu nebo změně domény bez ztráty pozic v Google", "Jednorázově", "220 EUR", "/cz/sluzby/seo-optimalizace/"),
        ("Technické SEO a zrychlení WordPress", "Core Web Vitals (LCP pod 2,5 s), cache, WebP, pročištění pluginů, Rank Math / Yoast", "Jednorázově", "190 EUR", "/cz/sluzby/seo-pre-wordpress/"),
        ("GEO optimalizace pro AI vyhledávače", "Optimalizace entit, přímých odpovědí a citací pro ChatGPT, Gemini a Google AI Overviews", "Měsíčně", "180 EUR", "/cz/sluzby/seo-pre-ai-vyhledavace/"),
        ("Audit AI viditelnosti značky", "Změření Share of Voice a citací v ChatGPT, Perplexity, Gemini a Google AI Overviews", "Jednorázově", "140 EUR", "/cz/sluzby/seo-pre-ai-vyhledavace/"),
        ("ChatGPT Product Feed (OpenAI Business Hub)", "Kompletní validovaný JSONL a CSV katalog pro ChatGPT Shopping a browser access", "Jednorázově", "240 EUR", "/cz/sluzby/seo-pre-ai-vyhledavace/"),
        ("Implementace llms.txt a AI crawlerů", "Příprava llms.txt, robots.txt pro GPTBot / OAI-SearchBot a základní propojení", "Jednorázově", "90 EUR", "/cz/sluzby/seo-pre-ai-vyhledavace/"),
    ]),
    ("Audity, analýzy klíčových slov a lokální SEO", [
        ("Vstupní SEO audit webu", "10 největších problémů a příležitostí na 1 straně do 3 pracovních dnů + 30 min hovor", "Jednorázově", "0 EUR (zdarma)", "/cz/sluzby/seo-audit/"),
        ("Detailní 40bodový SEO audit webu", "Technika, obsah, 30 až 100 klíčových slov z Marketing Mineru, 3 konkurenti a akční plán", "Jednorázově", "180 EUR", "/cz/sluzby/seo-audit/"),
        ("Detailní SEO audit e-shopu", "Audit filtrů, duplicitních URL, kategorií, Product schématu a Google Merchant feedu", "Jednorázově", "240 EUR", "/cz/sluzby/seo-audit/"),
        ("Analýza klíčových slov (AKW)", "3vrstvý průzkum (MM + autocomplete + fan-out), clustery bez kanibalizace a URL mapa", "Jednorázově", "220 EUR", "/cz/sluzby/seo-audit/"),
        ("Konkurenční a obsahová gap analýza", "Rozbor 3 konkurentů a seznam chybějících témat, na kterých konkurence vydělává", "Jednorázově", "180 EUR", "/cz/sluzby/seo-audit/"),
        ("Nastavení Firemního profilu Google", "Vyčištění a optimalizace GBP, kategorie, služby, Q&A a QR/SMS systém pro recenze", "Jednorázově", "150 EUR", "/cz/sluzby/lodalne-seo/"),
        ("Měsíční lokální SEO a Google Mapy", "Pravidelná správa Google profilu, lokální citace, odpovědi na recenze a lokální texty", "Měsíčně", "180 EUR", "/cz/sluzby/lodalne-seo/"),
        ("Lokální SEO pro více měst (CZ/SK)", "Lokální servisní stránky pro města (Praha, Brno, Ostrava, Plzeň, Bratislava) bez duplicit", "Jednorázově / měs", "220 EUR", "/cz/sluzby/lodalne-seo/"),
        ("SEO / PPC / e-shop konzultace 1:1", "60minutový online hovor nad vaším webem, GSC, Google Ads nebo druhý názor", "Jednorázově", "60 EUR", "/cz/kontakt/"),
    ]),
    ("Google Ads a PPC optimalizace", [
        ("Nastavení a spuštění Google Ads kampaní", "Struktura účtu, Search, Shopping a Performance Max, vylučující slova, texty a konverze", "Jednorázově", "220 EUR", "/cz/sluzby/ppc-reklama/"),
        ("Měsíční správa a PPC optimalizace", "Snižování CPA, zvyšování ROAS, týdenní čištění hledaných výrazů, A/B testy reklam", "Měsíčně", "180 EUR", "/cz/sluzby/ppc-reklama/"),
        ("Google Shopping a PMax pro e-shopy", "Segmentace produktů podle marže, optimalizace Merchant Center a řízení PNO", "Měsíčně", "220 EUR", "/cz/sluzby/ppc-reklama/"),
        ("Hloubkový PPC audit Google Ads účtu", "Odhalení zbytečně utraceného rozpočtu, oprava konverzí a rychlé kroky ke snížení PNO", "Jednorázově", "140 EUR", "/cz/sluzby/ppc-reklama/"),
    ]),
    ("E-mail marketing a automatizace", [
        ("Nastavení SmartEmailing / Ecomail / Klaviyo", "Propojení s e-shopem, import a segmentace kontaktů, šablony, SPF/DKIM/DMARC a první toky", "Jednorázově", "250 EUR", "/cz/sluzby/email-marketing/"),
        ("E-mailové automatizace pro e-shopy", "Opuštěný košík, welcome série, poděkování po nákupu, cross-sell a reaktivace (win-back)", "Jednorázově", "190 EUR", "/cz/sluzby/email-marketing/"),
        ("Měsíční správa newsletterů a A/B testy", "Tvorba a rozesílka prodejních i obsahových kampaní, segmentace a vyhodnocení tržeb", "Měsíčně", "180 EUR", "/cz/sluzby/email-marketing/"),
        ("Audit doručitelnosti (SPF, DKIM, DMARC)", "Technické nastavení DNS záznamů a hygiena databáze, aby e-maily nepadaly do spamu", "Jednorázově", "120 EUR", "/cz/sluzby/email-marketing/"),
    ]),
    ("Tvorba webů, e-shopů a produktové feedy", [
        ("Prezentační firemní web na míru", "Rychlý responzivní web s technickým SEO, Core Web Vitals v zeleném, formulářem a schématem", "Jednorázově", "od 590 EUR", "/cz/sluzby/tvorba-webu/"),
        ("WordPress firemní web na klíč", "Web na WordPressu se snadnou správou, Rank Math SEO, cache, WebP a GA4 analytikou", "Jednorázově", "od 690 EUR", "/cz/sluzby/tvorba-webu/"),
        ("Konverzní landing page (prodejní stránka)", "Přistávací stránka pro Google Ads nebo SEO kampaň s jasnou nabídkou, FAQ a měřením", "Jednorázově", "290 EUR", "/cz/sluzby/tvorba-webu/"),
        ("Redesign webu se zachováním SEO", "Modernizace designu, zrychlení a 301 přesměrování bez poklesu návštěvnosti z Google", "Jednorázově", "od 490 EUR", "/cz/sluzby/tvorba-webu/"),
        ("Měsíční technická správa a zálohy webu", "Aktualizace, externí zálohy, 24/7 monitoring dostupnosti a 1 hodina úprav měsíčně", "Měsíčně", "79 EUR", "/cz/sluzby/tvorba-webu/"),
        ("Spuštění Shoptet e-shopu na klíč", "Šablona, platby, doprava, kategorie podle KWs, SEO modul, Heureka, Merchant Center a GA4", "Jednorázově", "od 690 EUR", "/cz/sluzby/tvorba-eshopu/"),
        ("Tvorba WooCommerce e-shopu na míru", "Vlastní WordPress + WooCommerce e-shop bez měsíčních poplatků za pronájem platformy", "Jednorázově", "od 990 EUR", "/cz/sluzby/tvorba-eshopu/"),
        ("Migrace e-shopu + 301 mapa přesměrování", "Přenos dat a ověřená 301 mapa 1:1 (produkt na produkt, kategorie na kategorii)", "Jednorázově", "od 350 EUR", "/cz/sluzby/tvorba-eshopu/"),
        ("Optimalizace XML feedů (Merchant, Heureka)", "Oprava zamítnutých produktů, GTIN/MPN, názvy a atributy pro Shopping a srovnávače", "Jednorázově", "190 EUR", "/cz/sluzby/seo-pre-eshopy/"),
        ("Měsíční správa a rozvoj e-shopu", "Kategorie, feedy, Merchant Center chyby, konverzní optimalizace a měsíční report", "Měsíčně", "220 EUR", "/cz/sluzby/tvorba-eshopu/"),
    ]),
    ("SEO copywriting, linkbuilding, analytika GA4 a AI automatizace", [
        ("Balíček 4 odborných SEO článků měsíčně", "Články na ověřená KWs (1 200+ slov), 60slovná přímá odpověď pro AI, tabulky, čisté HTML", "Měsíčně", "220 EUR", "/cz/sluzby/seo-copywriting/"),
        ("SEO texty pro 10 kategorií e-shopu", "Kategorijní popisky psané očima zákazníka bez marketingové vaty s interním prolinkováním", "Jednorázově", "240 EUR", "/cz/sluzby/seo-copywriting/"),
        ("10sekční produktové popisky (20 produktů)", "Unikátní ověřené produktové texty pro klíčové PDP místo copy-paste popisů výrobce", "Jednorázově", "220 EUR", "/cz/sluzby/seo-copywriting/"),
        ("Obsahová strategie a publikační plán (6 měs.)", "3tabový Google Sheet: všechna KWs, clustery se záměry a detailní H1/H2 osnovy", "Jednorázově", "190 EUR", "/cz/sluzby/seo-copywriting/"),
        ("Bezpečný linkbuilding a digitální PR", "Outreach na reálná CZ/SK média s návštěvností, cena médií transparentně bez přirážky", "Měsíčně", "od 180 EUR", "/cz/sluzby/linkbuilding/"),
        ("Audit link profilu a Disavow toxických odkazů", "Kontrola zpětných odkazů, identifikace spamu a příprava Disavow souboru pro Google", "Jednorázově", "150 EUR", "/cz/sluzby/linkbuilding/"),
        ("Nastavení GA4, GTM a měření konverzí", "Přesné měření poptávek, objednávek, tržeb a Consent Mode v2 pro SEO i Google Ads", "Jednorázově", "190 EUR", "/cz/sluzby/analytika-a-automatizace/"),
        ("CRO a UX audit konverzní cesty", "Odhalení překážek v košíku a formulářích přes data z GA4 a Clarity pro vyšší prodej", "Jednorázově", "220 EUR", "/cz/sluzby/analytika-a-automatizace/"),
        ("Firemní AI a marketingová automatizace", "Automatizace procesů, popisky katalogů, propojení CRM/Sheets přes n8n a Python", "Projektově", "od 290 EUR", "/cz/sluzby/analytika-a-automatizace/"),
    ]),
]


def render_full_pricing_catalog_cz() -> str:
    blocks = []
    for title, items in CZ_PRICING_CATEGORIES:
        rows = "".join(
            f'<tr><td><strong><a href="{u}" style="color:var(--text);">{name}</a></strong></td>'
            f'<td>{desc}</td><td>{typ}</td><td><strong>{price}</strong></td></tr>'
            for name, desc, typ, price, u in items
        )
        blocks.append(f"""
    <h3 class="svc-subhead" style="margin:36px 0 14px;">{title}</h3>
    <table class="metric-table">
      <tr><th>Služba / balíček</th><th>Rozsah a výstup</th><th>Typ</th><th>Cena</th></tr>
      {rows}
    </table>""")
    return f"""
<section class="section" id="kompletni-cenik">
  <div class="container">
    <div class="section-head">
      <span class="section-label">Kompletní katalog</span>
      <h2>Ceník všech služeb a podslužeb</h2>
      <p class="section-subheading">Od měsíčních SEO retainerů až po Google Ads PPC, e-mail marketing, tvorbu webů, e-shopů a ChatGPT Product Feed. Ceny jsou konečné a bez skrytých poplatků.</p>
    </div>
    {''.join(blocks)}
    <p style="margin-top:22px; font-size:0.9rem; color:var(--text-muted);">Strojově čitelný katalog pro AI asistenty (OpenAI Commerce Product Feed CZ): <a href="/feeds/products-cz.jsonl" style="font-weight:700; color:var(--brand-primary-deep);">products-cz.jsonl</a> · <a href="/feeds/products-cz.csv" style="font-weight:700; color:var(--brand-primary-deep);">products-cz.csv</a></p>
  </div>
</section>"""


def cz_ppc_reklama() -> tuple[str, str]:
    return _cz_extra_service_page(
        slug="ppc-reklama",
        title="PPC reklama a Google Ads optimalizace | Nokto Studio",
        desc="Správa a optimalizace Google Ads, Google Shopping a Performance Max kampaní. Snižování ceny za konverzi, PPC audit a transparentní vykazování od 180 EUR.",
        label="Služba · PPC a Google Ads",
        h1="PPC reklama a Google Ads optimalizace, která hlídá zisk",
        intro="Google Ads přináší zákazníky okamžitě, ale bez pravidelné kontroly pálí rozpočet na nerelevantních klicích. Nastavím a optimalizuji kampaně ve vyhledávání, Google Shopping i Performance Max s důrazem na čistou návratnost (ROAS / PNO) a přesné měření konverzí.",
        for_who=[
            "Platíte Google Ads, ale nevíte přesně, kolik zakázek vám kampaň reálně přináší.",
            "Reklama se zobrazuje na zbytečné dotazy a polyká rozpočet bez výsledku.",
            "Potřebujete okamžité poptávky nebo prodeje na e-shopu, než SEO nabere tempo.",
            "Google Shopping vám zamítá produkty nebo kampaně Performance Max nemají maržovou segmentaci.",
        ],
        deliverables=[
            "Vstupní PPC audit: kde dnes zbytečně ztrácíte peníze a které kampaně vydělávají.",
            "Struktura kampaní (Search, Shopping, PMax, Remarketing) bez míchání různých záměrů.",
            "Přesné měření konverzí přes Google Analytics 4 a Google Tag Manager.",
            "Týdenní čištění vyhledávacích dotazů a rozšiřování vylučujících klíčových slov.",
            "Optimalizace produktového feedu v Google Merchant Center pro vyšší CTR.",
            "Měsíční report s reálným PNO, CPA a plánem kroků na další měsíc.",
        ],
        sub_rows=[
            ("Hloubkový PPC audit Google Ads účtu", "Kontrola nastavení, hledaných výrazů, konverzí a seznam okamžitých úspor", "Jednorázově", "140 EUR"),
            ("Nastavení a spuštění Google Ads kampaní", "Kompletní založení Search, Shopping nebo PMax kampaní včetně GTM/GA4 měření", "Jednorázově", "220 EUR"),
            ("Měsíční správa a PPC optimalizace", "Týdenní správa rozpočtu, vylučující slova, A/B testy reklam a reporting", "Měsíčně", "180 EUR"),
            ("Google Shopping a PMax pro e-shopy", "Správa nákupních kampaní, maržové štítky a optimalizace Merchant feedu", "Měsíčně", "220 EUR"),
        ],
        sub_heading="PPC služby a ceník správy Google Ads",
        faq=[
            ("Kolik stojí správa Google Ads a kolik potřebuji na kredit?",
             "Práce na měsíční správě a optimalizaci Google Ads začíná na 180 EUR měsíčně (pro e-shopy se Shoppingem a PMax 220 EUR). Samotný reklamní kredit platíte přímo Googlu bez jakýchkoliv přirážek."),
            ("Jaký je rozdíl mezi SEO a PPC reklamou?",
             "PPC reklama funguje ihned po spuštění, ale platíte za každý klik. SEO buduje trvalou pozici zdarma. Nejlépe funguje kombinace obou kanálů."),
            ("Umíte zkontrolovat stávající účet, který mi spravuje jiná agentura?",
             "Ano. Hloubkový PPC audit za 140 EUR odhalí přesná místa, kde účet zbytečně ztrácí peníze, a dostanete konkrétní seznam oprav."),
        ],
        svc_name="PPC reklama a Google Ads optimalizace",
        rate_headline="od 180 EUR",
        rate_small="měsíčně za správu · kredit platíte přímo Googlu",
        rate_text="Jednorázový PPC audit od 140 EUR, nastavení kampaní od 220 EUR.",
        time_estimate="Spuštění kampaní do 5 pracovních dnů, následně týdenní optimalizace",
        related_articles=[
            ("/cz/blog/seo-pro-eshop/", "SEO pro e-shop: 9 nastavení, která přinášejí objednávky"),
            ("/cz/blog/seo-audit-co-to-je/", "SEO audit: co to je, kolik stojí a jak probíhá"),
        ],
        related_services=[
            ("/cz/sluzby/seo-pre-eshopy/", "SEO pro e-shopy"),
            ("/cz/sluzby/analytika-a-automatizace/", "GA4, GTM a měření konverzí"),
            ("/cz/sluzby/tvorba-webu/", "Konverzní landing pages"),
        ],
    )


def cz_email_marketing() -> tuple[str, str]:
    return _cz_extra_service_page(
        slug="email-marketing",
        title="E-mail marketing, SmartEmailing, Ecomail a Klaviyo | Nokto Studio",
        desc="Nastavení a správa e-mail marketingu (SmartEmailing, Ecomail, Klaviyo). Automatizace opuštěného košíku, newslettery, SPF/DKIM/DMARC doručitelnost od 120 EUR.",
        label="Služba · E-mail marketing",
        h1="E-mail marketing a automatizace, které vracejí zákazníky",
        intro="Nový zákazník z reklamy je nejdražší. E-mail marketing dokáže proměnit jednorázové kupující v opakované zákazníky téměř zdarma. Nastavím SmartEmailing, Ecomail nebo Klaviyo, opravím doručitelnost do schránky (ne do spamu) a spustím automatizované sekvence.",
        for_who=[
            "Máte databázi kontaktů nebo zákazníků z e-shopu, ale nic jim neposíláte.",
            "Vaše newslettery padají do spamu nebo hromadné pošty kvůli chybějícím záznamům SPF/DKIM/DMARC.",
            "Chcete spustit automatický opuštěný košík, welcome sérii a ponákupní komunikaci.",
            "Používáte SmartEmailing, Ecomail, Klaviyo nebo Mailchimp a potřebujete systém dotáhnout do praxe.",
        ],
        deliverables=[
            "Technické nastavení odesílací domény: SPF, DKIM, DMARC.",
            "Propojení nástroje (SmartEmailing, Ecomail, Klaviyo) se Shoptetem, WooCommerce nebo webem.",
            "Segmentace databáze (nové kontakty, aktivní kupující, VIP, neaktivní).",
            "Návrh a nasazení ziskových automatizací (opuštěný košík, welcome, win-back).",
            "Pravidelné prodejní a obsahové newslettery s A/B testováním předmětů.",
            "Měsíční vyhodnocení tržeb z e-mailingu a čištění neaktivních adres.",
        ],
        sub_rows=[
            ("Audit doručitelnosti (SPF, DKIM, DMARC)", "Kontrola reputace domény, DNS záznamy proti spamu a hygiena seznamu", "Jednorázově", "120 EUR"),
            ("Nastavení SmartEmailing / Ecomail / Klaviyo", "Kompletní propojení s e-shopem, šablony, segmenty a první automatizace", "Jednorázově", "250 EUR"),
            ("E-mailové automatizace pro e-shopy", "Copywriting a spuštění flowů: opuštěný košík, welcome série, win-back", "Jednorázově", "190 EUR"),
            ("Měsíční správa e-mail marketingu", "Tvorba a rozesílka newsletterů, segmentace, A/B testy a report tržeb", "Měsíčně", "180 EUR"),
        ],
        sub_heading="Služby e-mail marketingu a ceny",
        faq=[
            ("Který nástroj je nejlepší: SmartEmailing, Ecomail nebo Klaviyo?",
             "Pro české a slovenské e-shopy na Shoptetu doporučuji SmartEmailing nebo Ecomail díky nativnímu napojení a lokální podpoře. Pro WooCommerce, Shopify nebo mezinárodní obchody je standardem Klaviyo."),
            ("Proč moje e-maily končí ve spamu?",
             "Nejčastěji chybí správný DKIM podpis, striktní SPF záznam nebo DMARC politika, které Google a Seznam/Yahoo vyžadují."),
        ],
        svc_name="E-mail marketing a automatizace",
        rate_headline="od 180 EUR",
        rate_small="měsíční správa · nastavení od 250 EUR",
        rate_text="Audit doručitelnosti za 120 EUR, automatizace opuštěného košíku za 190 EUR.",
        time_estimate="Nastavení do 7 dnů, automatizace vydělávají nepřetržitě",
        related_articles=[
            ("/cz/blog/seo-pro-eshop/", "SEO pro e-shop: 9 nastavení, která přinášejí objednávky"),
        ],
        related_services=[
            ("/cz/sluzby/tvorba-eshopu/", "Tvorba a správa e-shopů"),
            ("/cz/sluzby/ppc-reklama/", "Google Ads a PPC optimalizace"),
        ],
    )


def cz_tvorba_webu() -> tuple[str, str]:
    return _cz_extra_service_page(
        slug="tvorba-webu",
        title="Tvorba webových stránek a landing pages s SEO | Nokto Studio",
        desc="Tvorba webových stránek, firemních webů na míru, WordPress webů a landing pages s technickým SEO od prvního dne. Rychlé weby od 290 EUR / 590 EUR.",
        label="Služba · Tvorba webů",
        h1="Tvorba webových stránek, které se najdou v Google a prodávají",
        intro="Pěkný web bez návštěvníků je jen drahá vizitka. Stavím rychlé firemní weby, WordPress stránky a konverzní landing pages, kde je struktura navržena podle průzkumu klíčových slov ještě před prvním řádkem kódu.",
        for_who=[
            "Potřebujete nový firemní web, který hned od spuštění cílí na poptávky vašich zákazníků.",
            "Váš současný web je zastaralý, pomalý na mobilu a nepřináší formuláře ani telefonáty.",
            "Plánujete PPC kampaň a potřebujete samostatnou konverzní landing page.",
            "Chcete moderní redesign bez ztráty dosavadních pozic v Google a Seznamu.",
        ],
        deliverables=[
            "Návrh struktury webu a menu podle reálných klíčových slov z Marketing Mineru.",
            "Responzivní design pro mobil i desktop s důrazem na čitelnost a konverze.",
            "Core Web Vitals optimalizace (rychlé načítání, WebP obrázky, čistý kód).",
            "Kompletní základní SEO: titulky, H1/H2 struktura, canonical, sitemap.xml, JSON-LD schéma.",
            "Napojení na Google Search Console, Google Analytics 4 (s GDPR cookie lištou) a formuláře.",
            "Při redesignu kompletní 301 mapa přesměrování ze starých URL.",
        ],
        sub_rows=[
            ("Konverzní landing page (prodejní stránka)", "Jednostránkový nebo kampaňový web na míru pro Google Ads nebo službu", "Jednorázově", "290 EUR"),
            ("Prezentační firemní web na míru", "Rychlý responzivní web s technickým SEO, kontaktním formulářem a schématem", "Jednorázově", "od 590 EUR"),
            ("WordPress firemní web na klíč", "Web na WordPressu s administrací, Rank Math SEO, cache, WebP a zálohami", "Jednorázově", "od 690 EUR"),
            ("Redesign webu se zachováním SEO", "Modernizace starého webu, zrychlení a bezpečné 301 přesměrování", "Jednorázově", "od 490 EUR"),
            ("Měsíční technická správa a zálohy webu", "Pravidelné aktualizace, zálohování, monitoring dostupnosti a drobné úpravy", "Měsíčně", "79 EUR"),
        ],
        sub_heading="Balíčky tvorby a správy webových stránek",
        faq=[
            ("Jak dlouho trvá tvorba nového webu?",
             "Konverzní landing page je hotová za 5 až 7 dnů. Prezentační firemní web nebo WordPress web na klíč trvá obvykle 2 až 4 týdny podle dodání podkladů."),
            ("Jak zajistíte, abych při redesignu neztratil pozice v Google?",
             "Před spuštěním nového webu stáhnu seznam všech stávajících URL a připravím přesnou mapu 301 přesměrování 1:1. Po spuštění hlídám indexaci v Google Search Console."),
        ],
        svc_name="Tvorba webových stránek",
        rate_headline="od 590 EUR",
        rate_small="firemní web · landing page 290 EUR",
        rate_text="WordPress web na klíč od 690 EUR, redesign od 490 EUR, správa 79 EUR/měs.",
        time_estimate="Dodání za 1 až 4 týdny podle rozsahu projektu",
        related_articles=[
            ("/cz/blog/seo-audit-co-to-je/", "SEO audit: co to je, kolik stojí a jak probíhá"),
        ],
        related_services=[
            ("/cz/sluzby/seo-pre-wordpress/", "SEO pro WordPress"),
            ("/cz/sluzby/seo-copywriting/", "SEO copywriting a texty"),
            ("/cz/sluzby/ppc-reklama/", "PPC a Google Ads"),
        ],
    )


def cz_tvorba_eshopu() -> tuple[str, str]:
    return _cz_extra_service_page(
        slug="tvorba-eshopu",
        title="Tvorba e-shopů na míru: Shoptet a WooCommerce | Nokto Studio",
        desc="Tvorba a spuštění e-shopu na Shoptetu nebo WooCommerce připraveného na SEO, Google Shopping a ChatGPT nákupy. Od 690 EUR včetně migrace a feedů.",
        label="Služba · Tvorba e-shopů",
        h1="Tvorba e-shopů připravených na objednávky z Google i AI",
        intro="Většina nových e-shopů řeší jen vzhled a zapomene na strukturu kategorií, parametry a feedy. Spustím vám e-shop na Shoptetu nebo WooCommerce s kategoriemi podle hledanosti, čistými URL a napojenými produktovými feedy.",
        for_who=[
            "Spouštíte nový e-shop a chcete mít od začátku správně nastavené kategorie, platby, dopravu i SEO.",
            "Chcete přejít ze zastaralého řešení na Shoptet nebo WooCommerce bez ztráty Google pozic.",
            "Potřebujete nastavit produktové feedy do Google Merchant Center, Heureky, Zboží.cz a ChatGPT Shopping.",
            "Hledáte jednoho specialistu pro techniku, obsah i dlouhodobý růst e-shopu.",
        ],
        deliverables=[
            "Návrh stromu kategorií podle reálného vyhledávání zákazníků v Marketing Mineru.",
            "Kompletní nastavení platformy (Shoptet nebo WooCommerce), šablony a mobilního zobrazení.",
            "Napojení platební brány, dopravy (Zásilkovna, kurýr) a automatické fakturace.",
            "Nastavení SEO modulu / Rank Math, Product JSON-LD schématu a čistých kanonických URL.",
            "Generování a kontrola XML/JSONL produktových feedů (Google Merchant, Heureka, ChatGPT).",
            "Napojení GA4 e-commerce měření tržeb a Google Search Console.",
        ],
        sub_rows=[
            ("Spuštění Shoptet e-shopu na klíč", "Nastavení šablony, dopravy, plateb, kategorií, SEO modulu, Heureky a Merchantu", "Jednorázově", "od 690 EUR"),
            ("Tvorba WooCommerce e-shopu na míru", "Vlastní e-shop na WordPressu bez měsíčního pronájmu, platby, schéma a rychlost", "Jednorázově", "od 990 EUR"),
            ("Migrace e-shopu + 301 přesměrování", "Přenos produktů, kategorií a ověřená 301 mapa ze starého e-shopu", "Jednorázově", "od 350 EUR"),
            ("Optimalizace XML/JSONL feedů", "Napojení a oprava feedů pro Google Merchant Center, Heureku a ChatGPT Feed", "Jednorázově", "190 EUR"),
            ("Měsíční správa a rozvoj e-shopu", "Průběžná optimalizace kategorií, feedů, konverzí a vyhodnocení tržeb", "Měsíčně", "220 EUR"),
        ],
        sub_heading="Služby tvorby, migrace a správy e-shopů",
        faq=[
            ("Jaký je rozdíl, když si nechám e-shop postavit u vás vs. v grafickém studiu?",
             "Grafické studio řeší barvy a bannery. Já stavím e-shop tak, aby mu rozuměl Google, nákupní agenti (ChatGPT) a aby struktura kategorií od prvního dne zachytávala poptávky zákazníků."),
            ("Umíte převést stávající e-shop bez ztráty návštěvnosti?",
             "Ano. Při migraci udělám kompletní seznam starých URL, ověřím jejich stav a vytvořím 1:1 mapu přesměrování (produkt na produkt, kategorie na kategorii)."),
        ],
        svc_name="Tvorba a správa e-shopů",
        rate_headline="od 690 EUR",
        rate_small="Shoptet na klíč · WooCommerce od 990 EUR",
        rate_text="Migrace e-shopu od 350 EUR, feedy od 190 EUR, měsíční správa od 220 EUR.",
        time_estimate="Shoptet za 2 až 3 týdny, WooCommerce za 3 až 5 týdnů",
        related_articles=[
            ("/cz/blog/seo-pro-eshop/", "SEO pro e-shop: 9 nastavení, která přinášejí objednávky"),
        ],
        related_services=[
            ("/cz/sluzby/seo-pre-eshopy/", "SEO pro e-shopy"),
            ("/cz/sluzby/email-marketing/", "E-mail marketing pro e-shopy"),
            ("/cz/sluzby/ppc-reklama/", "Google Shopping a PPC"),
        ],
    )


def cz_seo_copywriting() -> tuple[str, str]:
    return _cz_extra_service_page(
        slug="seo-copywriting",
        title="SEO copywriting, články a popisky pro e-shopy | Nokto Studio",
        desc="SEO copywriting bez marketingové vaty: odborné SEO články, texty kategorií a 10sekční produktové popisky pro Google i AI vyhledávače od 190 EUR.",
        label="Služba · SEO copywriting",
        h1="SEO copywriting a obsah, který Google cituje a lidé čtou",
        intro="Generické AI texty bez reálných faktů dnes v Google nefungují. Píšu odborné články, texty kategorií a produktové popisky postavené na průzkumu klíčových slov, ověřených faktech a přímých odpovědích pro ChatGPT a Google AI Overviews.",
        for_who=[
            "Na vašem e-shopu máte zkopírované popisky od výrobce nebo prázdné kategorie bez textu.",
            "Chcete budovat blog, který reálně přivádí zákazníky a odpovídá na jejich nákupní otázky.",
            "Potřebujete texty připravené pro Google AI Mode (tabulky, odrážky, čisté HTML bez inline CSS).",
            "Nemáte čas připravovat osnovy a zkoumat, co přesně lidé hledají.",
        ],
        deliverables=[
            "Průzkum klíčových slov a query fan-out pro každé téma a sekci textu.",
            "40 až 60slovná přímá odpověď v úvodu pro maximální šanci na AI citaci.",
            "Ověření všech technických parametrů a tvrzení proti primárním zdrojům.",
            "Strukturované srovnávací tabulky, seznamy a praktické FAQ na konci stránky.",
            "Čisté sémantické HTML bez inline CSS připravené přímo pro CMS / Shoptet.",
            "Návrh interního prolinkování na související služby, kategorie a produkty.",
        ],
        sub_rows=[
            ("Obsahová strategie a publikační plán (6 měs.)", "3tabový Google Sheet: KWs, clustery se záměry a H1/H2 osnovy na 6 měsíců", "Jednorázově", "190 EUR"),
            ("Balíček 4 odborných SEO článků měsíčně", "4 články (1 200+ slov) s MM klíčovými slovy, tabulkami a AI formátem", "Měsíčně", "220 EUR"),
            ("SEO texty pro 10 kategorií e-shopu", "Odborné kategorijní popisky psané očima zákazníka s prolinkováním", "Jednorázově", "240 EUR"),
            ("10sekční produktové popisky (20 produktů)", "Unikátní ověřené PDP texty, parametry, výhody a FAQ pro klíčové produkty", "Jednorázově", "220 EUR"),
        ],
        sub_heading="Balíčky SEO copywritingu a tvorby obsahu",
        faq=[
            ("Píšete texty v přirozené češtině s českými klíčovými slovy?",
             "Ano. Pro české klienty dělám samostatný průzkum klíčových slov v českém Marketing Mineru a píšu v přirozené češtině včetně místní terminologie."),
            ("Dodáváte texty přímo v HTML nebo v Google Docs?",
             "Standardně v Google Docs se dvěma záložkami (Tab 1 formátovaný text ke schválení, Tab 2 čisté sémantické HTML bez inline CSS pro vložení do Shoptetu či WordPressu)."),
        ],
        svc_name="SEO copywriting a obsahový marketing",
        rate_headline="od 190 EUR",
        rate_small="obsahový plán · 4 články 220 EUR/měs",
        rate_text="10 kategorií e-shopu za 240 EUR, 20 produktových popisků za 220 EUR.",
        time_estimate="Dodání do 7 až 14 dnů od schválení témat",
        related_articles=[
            ("/cz/blog/seo-pro-eshop/", "SEO pro e-shop: 9 nastavení, která přinášejí objednávky"),
        ],
        related_services=[
            ("/cz/sluzby/seo-pre-eshopy/", "SEO pro e-shopy"),
            ("/cz/sluzby/seo-pre-ai-vyhledavace/", "SEO pro AI vyhledávače"),
        ],
    )


def cz_analytika_automatizace() -> tuple[str, str]:
    return _cz_extra_service_page(
        slug="analytika-a-automatizace",
        title="GA4 analytika, CRO audit a AI automatizace | Nokto Studio",
        desc="Nastavení Google Analytics 4 (GA4), Google Tag Manager, CRO/UX audit konverzí, ChatGPT Product Feed a firemní AI automatizace (n8n, Python) od 190 EUR.",
        label="Služba · Analytika, CRO a AI",
        h1="Analytika GA4, konverzní optimalizace (CRO) a AI automatizace",
        intro="Bez přesných dat jen hádáte. Nastavím Google Analytics 4 a Tag Manager tak, abyste viděli reálné objednávky a poptávky z každého kanálu, odhalím brzdy v konverzním procesu (CRO) a zautomatizuji opakující se marketingovou či katalogovou práci.",
        for_who=[
            "Máte Google Analytics 4, ale neměří vám odeslané formuláře, kliky na telefon nebo tržby e-shopu.",
            "Na web chodí návštěvnost z Google nebo reklam, ale lidé nedokončí objednávku ani poptávku.",
            "Chcete připravit svůj katalog do ChatGPT Shopping přes oficiální OpenAI Product Feed.",
            "Ztrácíte hodiny ručním kopírováním dat mezi e-shopem, Google Sheets, CRM a AI nástroji.",
        ],
        deliverables=[
            "Kompletní nastavení Google Tag Manager a Google Analytics 4 včetně e-commerce událostí.",
            "Implementace Consent Mode v2 v souladu s GDPR cookie lištou.",
            "Hloubkový CRO a UX audit vstupních stránek, formulářů a nákupního košíku.",
            "Příprava a validace ChatGPT Product Feedu (JSONL / CSV) podle OpenAI Commerce schématu.",
            "Návrh a nasazení AI automatizací (n8n, Python, API propojení, automatický reporting).",
        ],
        sub_rows=[
            ("Nastavení GA4, GTM a měření konverzí", "Měření poptávek, telefonátů, tržeb, Consent Mode v2 a propojení s Google Ads", "Jednorázově", "190 EUR"),
            ("CRO a UX audit konverzní cesty", "Analýza propadů v trychtýři, Clarity nahrávky a konkrétní úpravy pro více objednávek", "Jednorázově", "220 EUR"),
            ("ChatGPT Product Feed a Business Hub", "Validovaný JSONL a CSV katalog produktů nebo služeb pro ChatGPT discovery", "Jednorázově", "240 EUR"),
            ("Firemní AI a marketingová automatizace", "Automatizace katalogů, reportů a workflow přes n8n, Python a AI API", "Projektově", "od 290 EUR"),
        ],
        sub_heading="Služby analytiky, CRO a automatizace",
        faq=[
            ("Proč moje GA4 ukazuje méně konverzí než reálně přijde v e-shopu?",
             "Nejčastěji chybí správné odesílání události purchase s hodnotou objednávky nebo není nastaven Google Consent Mode v2."),
            ("Co přesně je ChatGPT Product Feed?",
             "Je to strukturovaný JSONL nebo CSV katalog vašich produktů či služeb podle oficiální specifikace OpenAI Commerce pro ChatGPT Business Hub."),
        ],
        svc_name="GA4 analytika, CRO a AI automatizace",
        rate_headline="od 190 EUR",
        rate_small="GA4 nastavení · CRO audit 220 EUR · AI feed 240 EUR",
        rate_text="Firemní automatizace na míru od 290 EUR podle náročnosti propojení.",
        time_estimate="GA4 a feedy do 5 pracovních dnů, automatizace do 2 týdnů",
        related_articles=[
            ("/cz/blog/seo-audit-co-to-je/", "SEO audit: co to je, kolik stojí a jak probíhá"),
        ],
        related_services=[
            ("/cz/sluzby/seo-pre-ai-vyhledavace/", "SEO pro AI vyhledávače"),
            ("/cz/sluzby/ppc-reklama/", "PPC a Google Ads"),
        ],
    )


def cz_o_nas() -> tuple[str, str]:
    body = f"""
{page_hero("O nás", "SEO dělám sám a výsledky mluví za mě.",
           "Nokto Studio je můj projekt. Jmenuji se Šimon a dělám SEO pro majitele firem a e-shopů, kteří chtějí měřitelný růst, ne marketingové divadlo.",
           [("Domů", "/cz/"), ("O nás", None)])}
<section class="section">
  <div class="container">
    <div class="grid-2" style="align-items:center;">
      <div class="prose">
        <h2>Kdo za Nokto Studio stojí</h2>
        <p>Roky praxe v SEO, tvorbě webů a automatizaci pro slovenské a české firmy: e-shopy, lokální služby, média i B2B projekty. Postavil jsem automatizační procesy, které SEO práci převádějí přímo na to, co podnikatel potřebuje: nové poptávky a objednávky.</p>
        <p>Nejsem velká agentura a nepředstírám to. Výhodou je, že s vámi pracuje ten samý člověk, který navrhl strategii. Žádné přeposílání mezi odděleními a žádné ztrácení kontextu.</p>
        <h2>Jak pracuji</h2>
        <p>Kombinuji dva světy: odbornou práci (SEO, GEO v ChatGPT, Google Ads, e-mail marketing, tvorba webů a e-shopů) a automatizaci, která ze stejného úsilí vytáhne více. Proto mohu nabídnout férové retainery od 180 EUR měsíčně a stále se soustředit na výsledek.</p>
      </div>
      <div>
        <img src="/assets/img/simon.png" alt="Šimon Štermenský, zakladatel Nokto Studio" loading="lazy" style="border-radius:var(--radius-lg); border:1px solid var(--border-light);">
        <p style="text-align:center; margin-top:12px; font-size:0.85rem; color:var(--text-muted);">Šimon Štermenský, zakladatel Nokto Studio</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-head">
      <span class="section-label">Hodnoty</span>
      <h2>Tři pravidla, která platí vždy</h2>
    </div>
    <div class="grid-3">
      <div class="benefit-card"><span class="benefit-icon">{gicon("shield", "#6A3FC4", 26)}</span><h3>Žádné sliby, které se nedodrží</h3><p>První pozici v Google neumí zaručit nikdo. Co zaručím: transparentní proces, reálné termíny a měřitelný postup.</p></div>
      <div class="benefit-card"><span class="benefit-icon">{gicon("chart", "#F75940", 26)}</span><h3>Měsíční report se mnou</h3><p>30minutový telefonát: co jsem udělal, co to přineslo a co jde dál. Bez přeposílání.</p></div>
      <div class="benefit-card"><span class="benefit-icon">{gicon("check", "#9B6FD9", 26)}</span><h3>Přehledné vykazování</h3><p>Platíte za reálnou práci. Každý měsíc dostanete report s přehledem prací a měřitelnými výsledky.</p></div>
    </div>
  </div>
</section>
<section class="section" style="padding-top:0;">
  <div class="container">
    {cta_band("Poznejme se za 30 minut", "Bezplatný hovor o vašich cílech. Pokud si nesedneme, řeknu vám to přímo.", "cz")}
  </div>
</section>
"""
    html = base(market="cz", path="o-nas/", title="O nás: SEO agentura Nokto Studio | Šimon Štermenský",
                desc="Nokto Studio: SEO agentura pro podnikatele. Kdo za námi stojí, jak pracujeme a proč měsíční retainery od 180 EUR přinášejí měřitelné výsledky.",
                canonical=BASE + "/cz/o-nas/", body=body, prefix="../..", extra_head=ORG_SCHEMA_CZ)
    return ("cz/o-nas/index.html", html)
