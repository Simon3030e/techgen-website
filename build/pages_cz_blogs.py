# -*- coding: utf-8 -*-
"""
Nokto Studio - 10 doplnujucich CZ blog postov pre plnu 1:1 paritu so SK verziou.
Kazdy post pouziva blog_post() z pages_cz2.py a odkazy na /cz/sluzby/... a /cz/blog/...
"""
from engine import _bars, _donut, _VIOLET, _ORANGE, _CERULEAN, _VIOLET_L


def _cz_flow_chart() -> str:
    steps = [("Hovor", "30 min + audit", "#6A3FC4"),
             ("Plán", "čísla a priority", "#9B6FD9"),
             ("Práce", "týdenní dávky", "#1DACD6"),
             ("Měření", "report měsíčně", "#F75940")]
    boxes, arrows = "", ""
    x = 10
    for i, (t, s, c) in enumerate(steps):
        boxes += (f'<rect x="{x}" y="30" width="120" height="64" rx="10" fill="#fff" '
                  f'stroke="{c}" stroke-width="2.5"/>'
                  f'<text x="{x+60}" y="58" text-anchor="middle" font-size="14" font-weight="700" fill="{c}">{t}</text>'
                  f'<text x="{x+60}" y="78" text-anchor="middle" font-size="11" fill="#5F6368">{s}</text>')
        if i < 3:
            ax = x + 124
            arrows += f'<line x1="{ax}" y1="62" x2="{ax+22}" y2="62" stroke="#9AA0A6" stroke-width="2"/><polygon points="{ax+22},57 {ax+30},62 {ax+22},67" fill="#9AA0A6"/>'
        x += 154
    return f'<svg viewBox="0 0 626 120" role="img" aria-label="4 kroky SEO procesu">{boxes}{arrows}</svg>'


def cz_blog_post_navod() -> tuple[str, str]:
    from pages_cz2 import blog_post
    sections = f"""
<h2>Co je SEO optimalizace a jak Google hodnotí web</h2>
<p>SEO (Search Engine Optimization) je optimalizace webu tak, aby ho Google a Seznam zařadily co nejvýše ve výsledcích vyhledávání. Vyhledávače hodnotí web podle tří hlavních skupin faktorů: <strong>technika</strong> (rychlost, indexace, strukturovaná data, mobilní verze), <strong>obsah</strong> (relevance k dotazu, kvalita, E-E-A-T signály) a <strong>autorita</strong> (zpětné odkazy, zmínky značky, Firemní profil Google).</p>
<p>Od roku 2024 nahradila metrika INP původní FID a od roku 2025 hrají zásadní roli signály E-E-A-T (Experience, Expertise, Authoritativeness, Trustworthiness) spolu s citacemi v AI Overviews. SEO tak už není jen o modrých odkazech, ale i o tom, zda vás cituje AI.</p>
<figure class="blog-chart">{_cz_flow_chart()}</figure>

<h2>Jak jsem udělal SEO na firemním webu: 250 kliků za 3 měsíce</h2>
<p>Konkrétní případ z praxe: firemní web, který jsem převzal s minimální organickou návštěvností. Po 3 měsících práce dosáhl 250 kliků z Google (+355 %) a 8 950 zobrazení měsíčně (+246 %). Práce zahrnovala:</p>
<ul>
<li><strong>Audit</strong>: odhalení 15 technických chyb (pomalé LCP 4,2 s, chybějící canonical, 404 chyby, chybějící schéma)</li>
<li><strong>Technická oprava</strong>: zrychlení LCP na 2,1 s, canonical tagy, 301 přesměrování, Organization + BreadcrumbList schéma</li>
<li><strong>6 obsahových stránek</strong> na reálné dotazy zákazníků (long-tail, nižší konkurence)</li>
<li><strong>Interní prolinkování</strong>: silné stránky předaly autoritu novým obsahům</li>
<li><strong>Firemní profil Google</strong>: kompletní nastavení, 359 zobrazení profilu za měsíc</li>
</ul>
<p><em>Zdroj: Google Search Console klienta, ukázka ze září 2026.</em></p>

<h2>Krok 1: Audit webu a klíčových slov</h2>
<p>Začněte bezplatnými nástroji: <strong>Google Search Console</strong> (indexace, kliky, dotazy), <strong>PageSpeed Insights</strong> (Core Web Vitals) a <strong>Marketing Miner</strong> (objemy hledání na českém trhu a obtížnost). Bezplatný vstupní audit udělám do 3 pracovních dnů, podrobný rozbor řeší <a href="/cz/sluzby/seo-audit/">SEO audit a analýza</a>.</p>

<h2>Krok 2: Plán s čísly</h2>
<p>Vyberte dotazy s reálným objemem a realistickou konkurencí. Nový web nevyhraje na obecné heslo „SEO optimalizace“ za týden, ale rychle uspěje na konkrétních long-tail a lokálních dotazech (např. „seo pro truhláře Brno“). Z auditu vznikne seznam 5 až 10 prioritních témat a technických úkolů.</p>

<h2>Krok 3: Týdenní práce</h2>
<h3>Technická optimalizace</h3>
<p>Cíl: LCP pod 2,5 s, INP pod 200 ms, CLS pod 0,1. Čistá sitemap.xml, správné canonical tagy a JSON-LD schéma (Organization, BreadcrumbList, Article/Product).</p>
<h3>Obsah na reálné dotazy</h3>
<p>Píšu <a href="/cz/sluzby/seo-optimalizace/">obsahové stránky</a> na dotazy ověřené v Marketing Mineru. Každá stránka má unikátní H1, přímou odpověď v prvních 60 slovech, logickou strukturu H2/H3 a interní odkazy.</p>
<h3>Firemní profil Google a lokální SEO</h3>
<p><a href="/cz/sluzby/lodalne-seo/">Lokální SEO a Firemní profil Google</a> přináší zákazníky z okolí nejrychleji: správné kategorie, služby, fotky, Q&amp;A a pravidelné recenze.</p>
<h3>AI viditelnost (GEO)</h3>
<p><a href="/cz/sluzby/seo-pre-ai-vyhledavace/">Optimalizace pro AI vyhledávače</a> zajišťuje, aby vás ChatGPT, Gemini a Google AI Overviews citovaly jako doporučenou firmu.</p>

<h2>Krok 4: Měření a report</h2>
<p>V Search Console sledujeme pozice, kliky a CTR; v Google Analytics 4 objednávky a poptávky z organického kanálu. Transparentní měsíční retainery najdete v <a href="/cz/cenik/">ceníku od 180 EUR měsíčně</a>.</p>

<h2>Za jak dlouho se objeví výsledky</h2>
<ul>
<li><strong>Long-tail dotazy</strong> (nižší konkurence): 2 až 4 měsíce</li>
<li><strong>Lokální dotazy</strong> (město + služba): 1 až 3 měsíce v Mapách</li>
<li><strong>Komerční dotazy</strong> (střední konkurence): 4 až 8 měsíců</li>
<li><strong>Hlavní dotazy</strong> (vysoká konkurence): 6 až 12 měsíců s linkbuildingem</li>
</ul>
"""
    faq = [
        ("Co je SEO optimalizace?",
         "Úprava techniky, obsahu a autority webu tak, aby ho Google a Seznam řadily co nejvýše na dotazy vašich zákazníků."),
        ("Za jak dlouho uvidím výsledky?",
         "První pohyby na méně konkurenčních dotazech za 2 až 4 měsíce, na hlavní oborové dotazy za 6 až 12 měsíců."),
        ("Kolik stojí SEO optimalizace?",
         "Měsíční retainery začínají na 180 EUR (Základ), 220 EUR (Růst) a 290 EUR (Autorita) včetně SEO nástrojů a AI reportingu. Podrobnosti v článku <a href='/cz/blog/kolik-stoji-seo/'>Kolik stojí SEO</a>."),
        ("Můžu si udělat SEO test sám?",
         "Ano, projděte si náš <a href='/cz/blog/seo-test-15-bodu/'>15bodový SEO test</a> zdarma za 30 minut."),
    ]
    return blog_post(
        slug="seo-optimalizace-navod", label="Návod", h1="SEO optimalizace: kompletní návod 2026",
        answer="SEO optimalizace je oprava technické stránky webu a tvorba obsahu na dotazy, které zákazníci reálně hledají. Funguje ve čtyřech krocích: audit, plán s čísly, týdenní práce a měsíční měření. První pohyby přicházejí za 2 až 4 měsíce, retainery začínají na 180 EUR měsíčně.",
        sections=sections, faq=faq,
        related=[("kolik-stoji-seo", "Kolik stojí SEO v roce 2026?"), ("seo-test-15-bodu", "SEO test: 15bodový kontrolní seznam")],
        services=[("/cz/sluzby/seo-optimalizace/", "SEO optimalizace webu"), ("/cz/sluzby/seo-audit/", "SEO audit a analýza")],
        date_iso="2026-09-16", date_display="16. 9. 2026",
    )


def cz_blog_post_kolik_stoji() -> tuple[str, str]:
    from pages_cz2 import blog_post
    price_chart = _bars([180, 220, 290], _VIOLET, ["Základ 180 EUR", "Růst 220 EUR", "Autorita 290 EUR"])
    sections = f"""
<h2>Cenové modely SEO na českém a slovenském trhu</h2>
<p>Na trhu existují tři hlavní cenové modely: transparentní měsíční retainer (180 až 290 EUR), agenturní paušál se smlouvou na 12 měsíců (často 300 až 1 500 EUR / 7 500 až 38 000 Kč měsíčně) a jednorázový projektový audit (od 180 EUR).</p>
<figure class="blog-chart">{price_chart}</figure>
<table class="metric-table">
<tr><th>Model</th><th>Cena měsíčně</th><th>Výhody</th><th>Nevýhody</th></tr>
<tr><td><strong>Transparentní retainer (Nokto Studio)</strong></td><td>180 až 290 EUR</td><td>SEO, GEO v ChatGPT, měření AI citací a nástroje v ceně</td><td>Omezená kapacita specialisty</td></tr>
<tr><td><strong>Paušál velké agentury</strong></td><td>300 až 1 500 EUR</td><td>Větší tým</td><td>Často nejasná náplň práce a roční závazek</td></tr>
<tr><td><strong>Jednorázový SEO audit</strong></td><td>od 180 EUR</td><td>Jasný akční plán bez závazku</td><td>Bez průběžné realizace a obsahu</td></tr>
</table>

<h2>Co ovlivňuje cenu SEO</h2>
<ol>
<li><strong>Rozsah webu</strong>: pětistránkový firemní web vyžaduje méně práce než e-shop s tisíci produkty a filtry.</li>
<li><strong>Konkurence v oboru</strong>: lokální řemeslník se dostane nahoru rychleji než e-shop s elektronikou.</li>
<li><strong>Množství nového obsahu</strong>: rozdíl mezi 2 až 4 stránkami měsíčně (Základ 180 EUR) a 6 až 8 stránkami (Autorita 290 EUR).</li>
</ol>

<h2>Co přesně dostanete v retainerech 180, 220 a 290 EUR</h2>
<ul>
<li><strong>Základ (180 EUR/měs)</strong>: technické SEO, on-page opravy, Firemní profil Google, GEO v ChatGPT a měření AI citací pro menší web.</li>
<li><strong>Růst (220 EUR/měs)</strong>: vše ze Základu plus pravidelné nové obsahové stránky, interní prolinkování, linkbuilding a analýza konkurence.</li>
<li><strong>Autorita (290 EUR/měs)</strong>: komplexní expanze témat, systematické budování entit pro AI, aktivní PR a 60minutová konzultace.</li>
</ul>

<h2>Skryté náklady, které jinde často neuvidíte</h2>
<p>Prémiové nástroje (Marketing Miner, crawlery, AI modely) jsou přímo v ceně balíčku. Zvlášť se hradí pouze přímý nákup odkazů a PR článků v médiích (bez jakékoliv přirážky) a případný kredit na Google Ads, který platíte přímo Googlu.</p>
"""
    faq = [
        ("Kolik stojí SEO měsíčně?",
         "V Nokto Studio jsou tři měsíční retainery bez závazků: 180 EUR (Základ), 220 EUR (Růst) a 290 EUR (Autorita). U velkých agentur se ceny běžně pohybují od 300 do 1 500 EUR měsíčně."),
        ("Je levné SEO za 50 EUR měsíčně reálné?",
         "Ne. Za 50 EUR nelze zaplatit odbornou práci, tvorbu obsahu ani profesionální SEO nástroje. Jde většinou o automatizované PDF bez reálných změn na webu."),
        ("Musím podepisovat smlouvu na 12 měsíců?",
         "Ne. Spolupráci můžete kdykoliv ukončit nebo změnit balíček ke konci měsíce bez sankcí."),
    ]
    return blog_post(
        slug="kolik-stoji-seo", label="Cena", h1="Kolik stojí SEO v roce 2026? Reálné ceny na trhu",
        answer="Transparentní SEO stojí 180 až 290 EUR měsíčně bez závazků (včetně GEO viditelnosti v ChatGPT, měření citací v Google AI a licencí nástrojů). Velké agentury účtují paušály 300 až 1 500 EUR měsíčně. Vstupní audit je zdarma, detailní 40bodový audit od 180 EUR.",
        sections=sections, faq=faq,
        related=[("seo-optimalizace-navod", "SEO optimalizace: kompletní návod 2026"), ("seo-audit-co-to-je", "SEO audit: co to je a jak probíhá")],
        services=[("/cz/cenik/", "Ceník: od 180 EUR měsíčně"), ("/cz/sluzby/seo-optimalizace/", "SEO optimalizace webu")],
        date_iso="2026-09-16", date_display="16. 9. 2026",
    )


def cz_blog_post_seo_test() -> tuple[str, str]:
    from pages_cz2 import blog_post
    donut = _donut([(4, _VIOLET, "Technika"), (4, _ORANGE, "Obsah"), (4, _CERULEAN, "Profil"), (3, _VIOLET_L, "AI")])
    sections = f"""
<h2>Jak použít tento 15bodový SEO test</h2>
<p>Projděte 15 kontrolních bodů ve čtyřech oblastech: technika (4), obsah (4), Firemní profil Google (4) a AI viditelnost (3). Nepotřebujete žádný placený nástroj, stačí Google Search Console, PageSpeed Insights a prohlížeč. Pokud selže více než 5 bodů, web každý den přichází o zákazníky.</p>
<figure class="blog-chart">{donut}</figure>

<h2>Technika (4 body)</h2>
<ol>
<li><strong>Načte se web na mobilu do 3 sekund?</strong> Ověřte v PageSpeed Insights (cíl LCP pod 2,5 s, INP pod 200 ms, CLS pod 0,1).</li>
<li><strong>Indexuje Google důležité stránky?</strong> Zadejte <code>site:vasedomena.cz</code> a zkontrolujte Search Console.</li>
<li><strong>Má každá stránka unikátní title s klíčovým slovem?</strong> Délka 50 až 60 znaků, žádné duplicitní titulky „Domů“.</li>
<li><strong>Jsou na stránkách interní odkazy?</strong> Minimálně 3 relevantní interní odkazy na každou důležitou kategorii a službu.</li>
</ol>

<h2>Obsah (4 body)</h2>
<ol start="5">
<li><strong>Má každá kategorie a služba alespoň 300 slov unikátního textu?</strong> Stránky bez textu jsou „thin content“.</li>
<li><strong>Odpovídají texty na reálné dotazy zákazníků?</strong> Cena, parametry, srovnání a FAQ místo frází o firmě.</li>
<li><strong>Řeší blog témata s reálnou hledaností?</strong> Návody a srovnání ověřené v Marketing Mineru místo firemních novinek.</li>
<li><strong>Nesou nadpisy H1 až H3 klíčová slova?</strong> Jeden unikátní H1 na stránku a logická hierarchie H2/H3.</li>
</ol>

<h2>Firemní profil Google (4 body)</h2>
<ol start="9">
<li><strong>Má profil správnou primární kategorii, služby a otevírací dobu?</strong></li>
<li><strong>Jsou fotky mladší než 6 měsíců (minimálně 10 reálných fotek)?</strong></li>
<li><strong>Máte alespoň 5 až 20 recenzí a odpovídáte na každou do 24 hodin?</strong></li>
<li><strong>Jsou v Q&amp;A sekci vyplněné nejčastější otázky zákazníků?</strong></li>
</ol>

<h2>AI viditelnost (3 body)</h2>
<ol start="13">
<li><strong>Doporučuje vás ChatGPT a AI Overviews při komerčních dotazech?</strong></li>
<li><strong>Odpovídá prvních 60 slov každé stránky přímo na hlavní otázku?</strong></li>
<li><strong>Má web validní strukturovaná data JSON-LD?</strong> Ověřte v Google Rich Results Testu.</li>
</ol>
"""
    faq = [
        ("Jak otestuji SEO webu zdarma?",
         "Pomocí tohoto 15bodového checklistu za 30 minut s bezplatnými nástroji Google Search Console, PageSpeed Insights a Rich Results Test."),
        ("Co dělat, když v testu selže více než 5 bodů?",
         "Objednejte si bezplatný vstupní <a href='/cz/sluzby/seo-audit/'>SEO audit</a>. Do 3 dnů dostanete 10 největších problémů a příležitostí s prioritami."),
    ]
    return blog_post(
        slug="seo-test-15-bodu", label="SEO test", h1="SEO test: 15bodový kontrolní seznam pro váš web",
        answer="Tento SEO test projde váš web za 30 minut v 15 kontrolních bodech: technika (4), obsah (4), Firemní profil Google (4) a AI viditelnost (3). Nepotřebujete žádný placený nástroj. Pokud selže více než 5 bodů, web ztrácí objednávky.",
        sections=sections, faq=faq,
        related=[("seo-audit-co-to-je", "SEO audit: co to je a kolik stojí"), ("seo-optimalizace-navod", "SEO optimalizace: kompletní návod 2026")],
        services=[("/cz/sluzby/seo-audit/", "SEO audit a analýza"), ("/cz/sluzby/seo-optimalizace/", "SEO optimalizace webu")],
        date_iso="2026-09-16", date_display="16. 9. 2026",
    )


def cz_blog_post_linkbuilding() -> tuple[str, str]:
    from pages_cz2 import blog_post
    price_chart = _bars([30, 120, 300, 800], _ORANGE, ["adresář", "oborový blog", "regionální média", "národní média"])
    sections = f"""
<h2>Co je zpětný odkaz a proč má váhu</h2>
<p>Zpětný odkaz (backlink) je hyperlink z cizího webu na váš. Google i Seznam ho čtou jako doporučení. Kvalitní odkaz z navštěvovaného oborového webu má mnohonásobně vyšší hodnotu než stovka odkazů ze spamových katalogů a PBN sítí, které Google detekuje a trestá.</p>
<figure class="blog-chart">{price_chart}</figure>

<h2>Kolik stojí odkaz na českém a slovenském trhu</h2>
<table class="metric-table">
<tr><th>Typ domény</th><th>Cena za odkaz</th><th>DR (Marketing Miner)</th><th>Kdy dává smysl</th></tr>
<tr><td><strong>Lokální adresář</strong> (firmy.cz, firmy.sk)</td><td>0 až 30 EUR</td><td>20 až 40</td><td>Lokální SEO, NAP konzistence</td></tr>
<tr><td><strong>Oborový blog</strong></td><td>50 až 120 EUR</td><td>30 až 50</td><td>Tematická relevance, anchor variabilita</td></tr>
<tr><td><strong>Regionální média</strong></td><td>150 až 300 EUR</td><td>40 až 60</td><td>Lokální autorita a mediální citace</td></tr>
<tr><td><strong>Národní média</strong> (iDnes, Seznam Zprávy, SME)</td><td>400 až 800 EUR</td><td>60+</td><td>Silná autorita pro konkurenční dotazy</td></tr>
</table>
<p>Práci na linkbuildingu účtuji v rámci měsíčních retainerů od 180 EUR, přičemž externí ceny médií vykazuji ve skutečné výši bez přirážky. Více detailů najdete na stránce <a href="/cz/sluzby/linkbuilding/">Linkbuilding a PR</a>.</p>

<h2>Čemu se vyhnout: 5 typů nebezpečných odkazů</h2>
<ol>
<li><strong>PBN sítě</strong> vytvořené výhradně pro prodej odkazů.</li>
<li><strong>Automatizované nástroje</strong> (komentářový a fórový spam).</li>
<li><strong>Katalogy bez návštěvnosti</strong> s DR pod 15.</li>
<li><strong>Site-wide odkazy v patičce</strong> jiných webů.</li>
<li><strong>Opakovaný přesný anchor text</strong> na stovkách domén.</li>
</ol>
"""
    faq = [
        ("Linkbuilding co to je?",
         "Získávání relevantních zpětných odkazů z kvalitních webů směrem na váš web za účelem zvýšení autority a pozic ve vyhledávačích."),
        ("Jak dlouho trvá, než zpětné odkazy pomohou?",
         "Nový odkaz se zaindexuje za 2 až 6 týdnů a plný dopad na pozice se projevuje za 4 až 12 týdnů."),
        ("Kolik odkazů potřebuji měsíčně?",
         "Malý firemní web potřebuje 2 až 4 kvalitní odkazy měsíčně, konkurenční e-shop 5 až 10."),
    ]
    return blog_post(
        slug="linkbuilding-co-to-je", label="Linkbuilding", h1="Linkbuilding: co to je, kolik stojí a jak ho dělat bezpečně",
        answer="Linkbuilding je získávání kvalitních zpětných odkazů z jiných webů. Reálná cena odkazu na CZ/SK trhu se pohybuje od 30 EUR (katalog) po 50 až 300 EUR (oborové weby a regionální média) a 400 až 800 EUR v celostátních médiích. Klíčem je relevance a reálná návštěvnost domény.",
        sections=sections, faq=faq,
        related=[("zpetne-odkazy-zdarma", "Zpětné odkazy zdarma: 8 ověřených metod"), ("kolik-stoji-seo", "Kolik stojí SEO v roce 2026?")],
        services=[("/cz/sluzby/linkbuilding/", "Linkbuilding a PR"), ("/cz/sluzby/seo-optimalizace/", "SEO optimalizace webu")],
        date_iso="2026-09-16", date_display="16. 9. 2026",
    )


def cz_blog_post_gbp() -> tuple[str, str]:
    from pages_cz2 import blog_post
    donut = _donut([(193, _VIOLET, "Mapy"), (166, _VIOLET_L, "Vyhledávání")])
    sections = f"""
<h2>Jak jsem získal 359 zobrazení firemního profilu za měsíc</h2>
<p>U lokální firmy s jednou provozovnou bez předchozího profilu dosáhl po kompletním nastavení a 2 měsících péče profil 359 zobrazení za měsíc (54 % přes Google Mapy a 46 % přes Google Vyhledávání) a 15 nových recenzí s průměrem 4,8 hvězdiček.</p>
<figure class="blog-chart">{donut}</figure>

<h2>8 kroků k silnému Firemnímu profilu Google</h2>
<ol>
<li><strong>Založení a ověření</strong>: použijte přesný název firmy bez nacpaných klíčových slov (jinak hrozí pozastavení profilu).</li>
<li><strong>Primární a sekundární kategorie</strong>: vyberte nejužší pravdivou kategorii a doplňte konkrétní služby s popisy a odkazy na web.</li>
<li><strong>Produkty s přímým odkazem</strong>: v sekci Produkty můžete přidat služby s cenou a tlačítkem na přesnou URL na webu.</li>
<li><strong>Aktuální fotky</strong>: alespoň 10 kvalitních fotografií provozovny, týmu a realizací.</li>
<li><strong>Q&amp;A sekce</strong>: vložte 3 až 5 nejčastějších otázek zákazníků a odpovězte na ně.</li>
<li><strong>Sběr recenzí přes SMS a QR kód</strong>: oslovte spokojeného zákazníka ihned po dokončení zakázky a na každou recenzi odpovězte do 24 hodin.</li>
<li><strong>NAP konzistence</strong>: stejný název, adresa a telefon na webu, v GBP i v katalozích (firmy.cz, živnostenský rejstřík).</li>
<li><strong>Pravidelné příspěvky a měření</strong>: sledujte zobrazení, volání a žádosti o trasu každý měsíc.</li>
</ol>
<p>Kompletní správu profilu řeší naše služba <a href="/cz/sluzby/lodalne-seo/">Lokální SEO a Google Mapy</a>.</p>
"""
    faq = [
        ("Je Firemní profil Google zdarma?",
         "Ano, založení i správa profilu jsou od Googlu zcela zdarma."),
        ("Jak získat více recenzí na Google?",
         "Pošlete zákazníkovi přímý odkaz na recenzi přes SMS nebo použijte QR kód na faktuře či vizitce ihned po poskytnutí služby."),
        ("Co je NAP konzistence?",
         "Jednotný zápis jména firmy (Name), adresy (Address) a telefonu (Phone) napříč webem, Google profilem a katalogy jako firmy.cz."),
    ]
    return blog_post(
        slug="firemni-profil-google-navod", label="Lokální SEO", h1="Firemní profil Google: návod od založení po hodnocení",
        answer="Firemní profil Google (Google Business Profile) nastavíte během jednoho dne: ověření, přesné kategorie, seznam služeb a produktů s URL, 10+ fotek, Q&A a systém sběru recenzí přes SMS/QR. Pro lokální firmy jde o nejrychlejší cestu k telefonátům a poptávkám zdarma.",
        sections=sections, faq=faq,
        related=[("lokalni-seo-pruvodce", "Lokální SEO: jak se dostat do Local 3-Pack"), ("seo-test-15-bodu", "SEO test: 15bodový kontrolní seznam")],
        services=[("/cz/sluzby/lodalne-seo/", "Lokální SEO a Firemní profil"), ("/cz/sluzby/seo-optimalizace/", "SEO optimalizace webu")],
        date_iso="2026-09-16", date_display="16. 9. 2026",
    )


def cz_blog_post_wordpress() -> tuple[str, str]:
    from pages_cz2 import blog_post
    wp_chart = _bars([4, 3, 3, 2], _CERULEAN, ["rychlost", "struktura", "schéma", "obsah"])
    sections = f"""
<h2>Yoast SEO vs. Rank Math: který plugin vybrat</h2>
<table class="metric-table">
<tr><th>Aspekt</th><th>Yoast SEO</th><th>Rank Math</th></tr>
<tr><td><strong>Cena</strong></td><td>Zdarma + Premium 99 EUR/rok</td><td>Zdarma (více funkcí) + Pro 59 EUR/rok</td></tr>
<tr><td><strong>Strukturovaná data</strong></td><td>Základní (Organization, Article)</td><td>Komplexní (více schémat v bezplatné verzi)</td></tr>
<tr><td><strong>Doporučení</strong></td><td>Ponechat na stávajících webech</td><td>První volba pro nové WordPress weby</td></tr>
</table>
<p><strong>Nikdy neinstalujte oba pluginy najednou.</strong> Generují duplicitní meta tagy a konfliktní JSON-LD schémata.</p>
<figure class="blog-chart">{wp_chart}</figure>

<h2>12 nastavení WordPressu pro lepší pozice</h2>
<ol>
<li><strong>Cache plugin</strong> (WP Rocket nebo LiteSpeed Cache) pro snížení LCP pod 2,5 s.</li>
<li><strong>WebP obrázky a lazy loading</strong> (ShortPixel / Imagify) pro úsporu 25 až 35 % objemu dat.</li>
<li><strong>Lokální Google Fonty</strong> místo pomalého načítání z cizího CDN.</li>
<li><strong>Kontrola LCP prvku</strong> v PageSpeed Insights (hero obrázek nesmí blokovat vykreslení).</li>
<li><strong>Permalinky na <code>/%postname%/</code></strong> místo <code>/?p=123</code>.</li>
<li><strong>XML Sitemap</strong> odeslaná do Google Search Console.</li>
<li><strong>Kontrola Nastavení > Čtení</strong> (nesmí být zaškrtnuto blokování vyhledávačů) a čistý robots.txt.</li>
<li><strong>Unikátní šablony titulků</strong> (50 až 60 znaků s klíčovým slovem).</li>
<li><strong>Meta popisky</strong> psané podle reálných dotazů zákazníků (150 až 160 znaků).</li>
<li><strong>JSON-LD schéma</strong> (Organization, Article, LocalBusiness, Product pro WooCommerce).</li>
<li><strong>Popisné alt texty</strong> u všech obrázků v knihovně médií.</li>
<li><strong>Interní prolinkování</strong>: alespoň 3 interní odkazy z každé důležité stránky.</li>
</ol>
<p>Chcete nastavení vyřešit bez rizika? Podívejte se na službu <a href="/cz/sluzby/seo-pre-wordpress/">SEO pro WordPress</a>.</p>
"""
    faq = [
        ("Který SEO plugin pro WordPress je lepší?",
         "Pro nové weby doporučuji Rank Math díky bohatším funkcím v bezplatné verzi. Pokud už web běží na Yoast SEO a funguje dobře, není nutné migrovat."),
        ("Jak zrychlit pomalý WordPress web?",
         "Nasaďte cache plugin (LiteSpeed Cache nebo WP Rocket), převeďte obrázky do WebP, odstraňte nadbytečné pluginy a načtěte fonty lokálně."),
    ]
    return blog_post(
        slug="seo-wordpress", label="WordPress", h1="SEO pro WordPress: 12 nastavení, která je třeba udělat",
        answer="WordPress SEO stojí na 12 konkrétních nastaveních: jeden SEO plugin (Rank Math nebo Yoast), cache + WebP obrázky (LCP pod 2,5 s), čisté permalinky /%postname%/, XML sitemap, povolený robots.txt, meta šablony, JSON-LD schéma, alt texty a interní prolinkování.",
        sections=sections, faq=faq,
        related=[("seo-optimalizace-navod", "SEO optimalizace: kompletní návod 2026"), ("kolik-stoji-seo", "Kolik stojí SEO v roce 2026?")],
        services=[("/cz/sluzby/seo-pre-wordpress/", "SEO pro WordPress"), ("/cz/sluzby/tvorba-webu/", "Tvorba webových stránek")],
        date_iso="2026-09-16", date_display="16. 9. 2026",
    )


def cz_blog_post_ai_vyhledavani() -> tuple[str, str]:
    from pages_cz2 import blog_post
    sections = """
<h2>Proč klasické SEO v roce 2026 nestačí a co je GEO</h2>
<p>GEO (Generative Engine Optimization) optimalizuje váš web pro AI odpovědní systémy jako ChatGPT Search, Perplexity, Gemini a Google AI Overviews. Zatímco tradiční SEO cílí na proklik z modrého odkazu, GEO cílí na přímou citaci vaší značky a konkrétní URL v odpovědi umělé inteligence.</p>
<table class="metric-table">
<tr><th>Parametr</th><th>Tradiční SEO</th><th>Generativní GEO (2026)</th></tr>
<tr><td><strong>Cíl</strong></td><td>Pozice a proklik v SERP</td><td>Přímá citace a doporučení v AI odpovědi</td></tr>
<tr><td><strong>Formát obsahu</strong></td><td>Delší texty s klíčovými slovy</td><td>Stručné faktické bloky (40 až 60 slov) a tabulky</td></tr>
<tr><td><strong>Klíčový signál</strong></td><td>Zpětné odkazy a anchor text</td><td>Informační hustota, JSON-LD entity a konzistence</td></tr>
</table>

<h2>Pravidlo 40 až 60 slov a průchod AI crawlerů</h2>
<p>Pod každým hlavním nadpisem H2 umístěte 40 až 60slovný odstavec s přímou faktickou odpovědí a čísly. Současně zkontrolujte v souboru <code>robots.txt</code>, zda neblokujete boty <code>GPTBot</code>, <code>OAI-SearchBot</code>, <code>ClaudeBot</code> a <code>PerplexityBot</code>, a doplňte soubor <code>llms.txt</code> s přehledem vašich služeb a cen.</p>

<h2>Kontrolní seznam pro AI viditelnost</h2>
<ol>
<li>Otestujte své hlavní komerční dotazy přímo v ChatGPT a Perplexity.</li>
<li>Sledujte záložku AI funkcí v Google Search Console.</li>
<li>Doplňte validní JSON-LD schémata (Organization, Service, Product, FAQPage).</li>
<li>Pro e-shopy a služby nasazujte strukturovaný <a href="/cz/sluzby/seo-pre-ai-vyhledavace/">ChatGPT Product Feed</a>.</li>
</ol>
"""
    faq = [
        ("Co je GEO (Generative Engine Optimization)?",
         "Optimalizace obsahu, entit a strukturovaných dat tak, aby ChatGPT, Perplexity a Google AI Overviews vaši firmu citovaly a doporučovaly zákazníkům."),
        ("Jak se dostat do doporučení ChatGPT?",
         "Kombinací jasných faktických odpovědí (40 až 60 slov), povolených AI crawlerů v robots.txt, JSON-LD schémat a případně nahraného OpenAI Product Feedu."),
    ]
    return blog_post(
        slug="ai-vyhledavani-overviews", label="AI & GEO",
        h1="Jak se dostat do odpovědí ChatGPT, Perplexity a Google AI Overviews: Průvodce GEO 2026",
        answer="Získat citace v ChatGPT, Perplexity a Google AI Overviews vyžaduje přechod k entitnímu GEO: 40 až 60slovné přímé odpovědi pod nadpisy, srovnávací tabulky, validní JSON-LD schémata, povolené AI crawlery (GPTBot, OAI-SearchBot) v robots.txt a strukturovaný llms.txt.",
        sections=sections, faq=faq,
        related=[("seo-optimalizace-navod", "SEO optimalizace: kompletní návod 2026"), ("seo-test-15-bodu", "SEO test: 15bodový kontrolní seznam")],
        services=[("/cz/sluzby/seo-pre-ai-vyhledavace/", "SEO pro AI vyhledávače"), ("/cz/sluzby/analytika-a-automatizace/", "ChatGPT Product Feed a AI")],
        date_iso="2026-11-11", date_display="11. 11. 2026",
    )


def cz_blog_post_shoptet_seo() -> tuple[str, str]:
    from pages_cz2 import blog_post
    sections = """
<h2>Proč má Shoptet skvělý základ, ale v základu nestačí</h2>
<p>Shoptet je nejrozšířenější e-shopová platforma v Česku a na Slovensku. Ve výchozím nastavení však generuje duplicitní URL z parametrických filtrů, nechává kategorie bez unikátního textu a přebírá totožné popisy produktů od dodavatelů.</p>

<h2>Architektura kategorií a parametrické filtry</h2>
<table class="metric-table">
<tr><th>Prvek kategorie</th><th>Chyba v základu</th><th>Správné Shoptet SEO</th></tr>
<tr><td><strong>H1 nadpis</strong></td><td>Obecný název ze skladu</td><td>Hledané klíčové slovo z Marketing Mineru</td></tr>
<tr><td><strong>Popis kategorie</strong></td><td>Prázdný nebo zkopírovaný</td><td>300 až 500 slov pro kupujícího (výběr, materiály)</td></tr>
<tr><td><strong>Parametrické filtry</strong></td><td>Indexované tisíce kombinací</td><td>Canonical na hlavní kategorii, index jen hledaných filtrů</td></tr>
</table>

<h2>Unikátní popisy bestsellerů a XML feedy</h2>
<p>U 20 % nejprodávanějších produktů přepište úvodní odstavce a přidejte srovnávací parametry i FAQ. Současně zkontrolujte v XML feedech pro Google Merchant Center, Heureku a Zboží.cz platné kódy EAN/GTIN a správné kategorie Google. Podrobněji na stránce <a href="/cz/sluzby/seo-pre-eshopy/">SEO pro e-shopy</a>.</p>
"""
    faq = [
        ("Je Shoptet vhodný pro SEO?",
         "Ano, patří k nejlepším krabicovým platformám v CZ/SK. Vyžaduje však úpravu kanonických tagů u filtrů, texty kategorií a unikátní popisy klíčových produktů."),
        ("Kolik stojí SEO optimalizace Shoptet e-shopu?",
         "Měsíční spolupráce pro e-shopy začíná od 180 až 220 EUR měsíčně, případně jednorázový <a href='/cz/sluzby/seo-audit/'>SEO audit e-shopu</a> za 240 EUR."),
    ]
    return blog_post(
        slug="shoptet-seo-navod", label="E-shop SEO",
        h1="Shoptet SEO: 11 technických a obsahových nastavení pro růst tržeb z Google",
        answer="Shoptet SEO stojí na třech pilířích: architektuře kategorií podle reálné hledanosti, správné kanonizaci parametrických filtrů bez duplicitních URL a unikátních popisech kategorií a klíčových produktů doplněných o čisté XML feedy pro Google Merchant Center a Heureku.",
        sections=sections, faq=faq,
        related=[("seo-pro-eshop", "SEO pro e-shop: 9 nastavení, která přinášejí objednávky"), ("kolik-stoji-seo", "Kolik stojí SEO v roce 2026?")],
        services=[("/cz/sluzby/seo-pre-eshopy/", "SEO pro e-shopy"), ("/cz/sluzby/tvorba-eshopu/", "Tvorba Shoptet e-shopu")],
        date_iso="2026-11-11", date_display="11. 11. 2026",
    )


def cz_blog_post_lokalni_seo() -> tuple[str, str]:
    from pages_cz2 import blog_post
    sections = """
<h2>Proč lokální vyhledávání přináší nejvyšší konverzi</h2>
<p>Lokální SEO cílí na zákazníky, kteří hledají službu přímo ve vašem městě (např. „autoservis Brno“, „advokát Praha“). Pozice v prvních třech výsledcích mapy (Local 3-Pack) přináší přímé telefonáty a žádosti o trasu bez placení za proklik.</p>

<h2>Čtyři hlavní pilíře lokálního SEO</h2>
<ul>
<li><strong>Firemní profil Google</strong>: nejužší pravdivá primární kategorie, služby, produkty s odkazy na web, fotky a aktuální otevírací doba.</li>
<li><strong>Lokální přistávací stránky</strong>: samostatné stránky pro města s reálnými referencemi z dané lokality, nikoliv duplicitní texty s vyměněným názvem města.</li>
<li><strong>NAP konzistence</strong>: shodný název, adresa a telefon na webu, v GBP a na firmy.cz.</li>
<li><strong>Systematický sběr recenzí</strong> a strukturovaná data <code>LocalBusiness</code> s GPS souřadnicemi.</li>
</ul>
<p>Více o nastavení najdete na stránce <a href="/cz/sluzby/lodalne-seo/">Lokální SEO a Google Mapy</a>.</p>
"""
    faq = [
        ("Co je Local 3-Pack?",
         "Trojice firem zobrazená přímo na mapě Google nad běžnými organickými výsledky při lokálních dotazech."),
        ("Můžu dělat lokální SEO bez kamenné prodejny?",
         "Ano, v profilu nastavíte obsluhovanou oblast (Service Area Business) a skryjete domácí adresu."),
    ]
    return blog_post(
        slug="lokalni-seo-pruvodce", label="Lokální SEO",
        h1="Lokální SEO pro firmy: Jak získat zákazníky z Google Map a lokálního vyhledávání",
        answer="Lokální SEO dostává malé a střední firmy do první trojice v Google Mapách (Local 3-Pack). Rozhodují tři faktory: relevance Firemního profilu Google, vzdálenost od hledajícího a autorita budovaná přes recenze, NAP konzistenci (např. firmy.cz) a unikátní lokální stránky měst.",
        sections=sections, faq=faq,
        related=[("firemni-profil-google-navod", "Firemní profil Google: návod"), ("seo-optimalizace-navod", "SEO optimalizace: kompletní návod 2026")],
        services=[("/cz/sluzby/lodalne-seo/", "Lokální SEO a Google Mapy"), ("/cz/sluzby/seo-audit/", "SEO audit a analýza")],
        date_iso="2026-11-11", date_display="11. 11. 2026",
    )


def cz_blog_post_zpetne_odkazy() -> tuple[str, str]:
    from pages_cz2 import blog_post
    sections = """
<h2>Kvalita před kvantitou</h2>
<p>Jeden kontextový odkaz z reálně navštěvovaného oborového webu má mnohonásobně vyšší hodnotu než desítky odkazů z prázdných PR webů a katalogů. Zpětné odkazy lze budovat i bez rozpočtu na nákup článků.</p>

<h2>5 bezpečných metod bez rozpočtu na média</h2>
<ol>
<li><strong>Odkazy od dodavatelů a partnerů</strong>: sekce „Kde koupit“ nebo „Naši partneři“ u výrobců, jejichž produkty prodáváte.</li>
<li><strong>Referenční případové studie (testimonials)</strong>: napište recenzi nástrojům a softwaru, které ve firmě používáte.</li>
<li><strong>Přeměna neprolinkovaných zmínek značky</strong>: vyhledejte zmínky vaší značky bez odkazu (<code>"Vaše Značka" -site:vasedomena.cz</code>) a požádejte autora o doplnění linku.</li>
<li><strong>Lokální komunitní a sponzorská partnerství</strong>: weby spolků, škol, konferencí a obcí.</li>
<li><strong>Tvorba užitečného obsahu (Linkable Asset)</strong>: oborové kalkulačky, šablony ke stažení nebo vlastní cenové průzkumy.</li>
</ol>
<p>Podívejte se také na kompletní postup na stránce <a href="/cz/sluzby/linkbuilding/">Linkbuilding a digitální PR</a>.</p>
"""
    faq = [
        ("Kolik zpětných odkazů potřebuje nový web?",
         "Pro start v méně konkurenčních oborech často stačí 5 až 10 silných odkazů od partnerů, dodavatelů a z ověřených lokálních registrů."),
        ("Jaký je rozdíl mezi dofollow a nofollow odkazem?",
         "Dofollow odkaz přímo předává autoritu (PageRank), nofollow ji formálně nepředává, ale přivádí návštěvnost a tvoří přirozený profil."),
    ]
    return blog_post(
        slug="zpetne-odkazy-zdarma", label="Linkbuilding",
        h1="Zpětné odkazy zdarma: 8 ověřených metod bezpečného linkbuildingu bez rozpočtu",
        answer="Kvalitní zpětný odkaz nemusíte vždy draze kupovat. Bezplatný linkbuilding využívá reálné obchodní vztahy: odkazy ze sekcí partnerů u vašich dodavatelů, případové studie pro softwarové firmy, doplnění odkazů k neprolinkovaným zmínkám značky a užitečné nástroje či šablony.",
        sections=sections, faq=faq,
        related=[("linkbuilding-co-to-je", "Linkbuilding: co to je a kolik stojí"), ("seo-optimalizace-navod", "SEO optimalizace: kompletní návod 2026")],
        services=[("/cz/sluzby/linkbuilding/", "Linkbuilding a autorita"), ("/cz/sluzby/seo-audit/", "SEO audit a analýza")],
        date_iso="2026-11-11", date_display="11. 11. 2026",
    )
