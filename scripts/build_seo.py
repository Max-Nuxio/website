#!/usr/bin/env python3
# Genereert de SEO-landingspagina's van Nuxio (statische HTML) en sitemap.xml.
# Gebruik: python3 scripts/build_seo.py   (vanuit de repo-root)
# Teksten staan in PAGES hieronder. Alleen feiten die op nuxio.nl staan.
import json, os, html, datetime, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.nuxio.nl"
TODAY = datetime.date.today().isoformat()
E = html.escape
ORG_ID = BASE + "/#organization"
CTA_URL = "/#contact"

MARK = ('<svg viewBox="110 180 590 415" aria-hidden="true">'
        '<polygon points="265,192 390,192 243,583 122,583" fill="#2A5C45"/>'
        '<polygon points="400,228 483,383 428,527 343,375" fill="#2A5C45"/>'
        '<polygon points="567,192 688,192 548,583 428,583" fill="#2A5C45"/></svg>')

LINKS = [
    ("/website-laten-maken/", "Website laten maken"),
    ("/webdesign-rotterdam/", "Webdesign Rotterdam"),
    ("/website-laten-maken-zzp/", "Website laten maken als zzp'er"),
    ("/betaalbare-website-laten-maken/", "Betaalbare website laten maken"),
]

PAGES = [
 {
  "path": "/website-laten-maken/",
  "title": "Website laten maken? Op maat gebouwd door Nuxio",
  "desc": "Laat je website op maat bouwen door Nuxio. Je praat direct met de bouwer, krijgt binnen een werkdag een offerte en een compacte site staat binnen 5 dagen live.",
  "crumb": "Website laten maken",
  "kicker": "Website laten maken",
  "h1": "Een website laten maken die bij jouw zaak past",
  "lead": "Nuxio is het bedrijf van Max Paardekam, web developer uit Rotterdam. Nuxio bouwt websites op maat voor lokale ondernemers. Elke site wordt vanaf nul ontworpen en gebouwd, in de stijl van jouw zaak.",
  "service": "Websites op maat laten bouwen",
  "sections": [
   ("Wat je krijgt als je een website laat maken bij Nuxio", [
     ("p", "Je krijgt een website die speciaal voor jouw zaak is ontworpen en gebouwd. Mobielvriendelijk, met een contactformulier dat gewoon werkt. Wat er verder bij hoort, kies je zelf:"),
     ("ul", ["Eigen ontwerp in de stijl van jouw zaak (altijd)",
             "Mobielvriendelijk (altijd)",
             "Het aantal pagina's dat jij nodig hebt",
             "Een contactformulier, zodat klanten je makkelijk bereiken",
             "Eventueel een blog, een boekingssysteem of een webshop",
             "SEO-basis, zodat je site goed vindbaar kan zijn in Google",
             "Google Analytics, als je wilt zien hoeveel bezoekers je site krijgt",
             "Onderhoud en hosting, als je dat uit handen wilt geven"]),
     ("p", "Op de <a href=\"/#bouwstenen\">homepage</a> tik je aan welke onderdelen je wilt. Dat lijstje gaat mee naar het gesprek."),
   ]),
   ("Zo gaat het: van gesprek tot live", [
     ("ol", ["<b>We praten.</b> Je vertelt over je zaak, je klanten en wat je website moet doen. Nog niets vastgelegd, nog niets betaald.",
             "<b>Je krijgt een offerte.</b> Binnen een werkdag: wat er gebouwd wordt, wanneer het live staat en wat het kost. Jij beslist.",
             "<b>Max bouwt.</b> Je site wordt vanaf nul ontworpen en gebouwd, in de stijl van jouw zaak.",
             "<b>Je gaat live.</b> Daarna kan Max het onderhoud regelen."]),
   ]),
   ("Hoe lang duurt het?", [
     ("p", "Een compacte website staat binnen 5 dagen live. Komt er een blog, boekingssysteem of webshop bij, dan duurt het langer. De planning staat dan in je offerte, zodat je vooraf weet waar je aan toe bent."),
   ]),
   ("Wat kost een website laten maken?", [
     ("p", "Nuxio werkt niet met een prijslijst of vaste pakketten, want elke zaak heeft iets anders nodig. Na een kort gesprek krijg je binnen een werkdag een offerte op maat. Je betaalt in twee delen: 50% vooraf en 50% bij oplevering. Lees meer over <a href=\"/betaalbare-website-laten-maken/\">een betaalbare website laten maken</a>."),
   ]),
   ("Voor wie bouwt Nuxio websites?", [
     ("p", "Voor lokale ondernemers: restaurants en caf\u00e9s, kappers en beauty, sportclubs, fysiotherapeuten, tandartsen, lokale winkels, coaches en schoonheidsspecialisten. Ook als je nog geen website hebt of een bestaande site wilt vervangen. Werk je alleen? Kijk dan bij <a href=\"/website-laten-maken-zzp/\">een website laten maken als zzp'er</a>."),
   ]),
  ],
  "faq": [
   ("Hoe werkt een website laten maken bij Nuxio?", "Eerst praat je met Max over je zaak en wat de site moet doen. Binnen een werkdag krijg je een offerte. Ga je akkoord, dan bouwt Max de site vanaf nul en zet hij hem live."),
   ("Hoe lang duurt het om een website te laten maken?", "Een compacte website staat binnen 5 dagen live. Met een blog, boekingssysteem of webshop duurt het langer; die planning staat in je offerte."),
   ("Wat kost een website bij Nuxio?", "Nuxio heeft geen prijslijst. Na een gesprek krijg je binnen een werkdag een offerte op maat. Je betaalt 50% vooraf en 50% bij oplevering."),
   ("Is de website geschikt voor mobiele telefoons?", "Ja. Elke website van Nuxio is mobielvriendelijk."),
   ("Kan Nuxio mijn bestaande website vernieuwen?", "Ja. Een bestaande website vernieuwen kan ook. Kies in het contactformulier \u201cMijn huidige site vernieuwen\u201d."),
   ("Met wie heb ik contact?", "Direct met Max, de bouwer zelf. Geen accountmanager en geen ticketsysteem. Je bereikt hem via het contactformulier op nuxio.nl of via support@nuxio.nl, en je hoort binnen een werkdag van hem."),
  ],
 },
 {
  "path": "/webdesign-rotterdam/",
  "title": "Webdesign Rotterdam: website op maat | Nuxio",
  "desc": "Webdesign in Rotterdam door Max Paardekam van Nuxio. Websites op maat voor lokale ondernemers, met een offerte binnen een werkdag. Je praat direct met de bouwer.",
  "crumb": "Webdesign Rotterdam",
  "kicker": "Webdesign Rotterdam",
  "h1": "Webdesign in Rotterdam, door een bouwer uit Rotterdam",
  "lead": "Nuxio is een webdesign- en webdevelopmentbedrijf van Max Paardekam uit Rotterdam. Hij bouwt websites op maat voor lokale ondernemers, vanaf nul en in de stijl van jouw zaak.",
  "service": "Webdesign en websiteontwikkeling op maat",
  "sections": [
   ("Een webdesigner uit Rotterdam voor de zaak om de hoek", [
     ("p", "Max is web developer uit Rotterdam en studeert naast Nuxio Creative Software Development aan het Grafisch Lyceum Rotterdam. Nuxio is gebouwd voor lokale ondernemers: de kapper, het caf\u00e9, de sportclub, de fysiotherapeut, de tandarts, de winkel in de straat of de coach die op zichzelf werkt."),
     ("p", "Je hebt geen bureau met accountmanagers en ticketsysteem. Je praat met de persoon die jouw site bouwt."),
   ]),
   ("Wat een lokale ondernemer van een website nodig heeft", [
     ("p", "Mensen zoeken vaak op wat ze nodig hebben en waar ze het willen. Een goede lokale website maakt in een paar seconden duidelijk wie je bent, wat je doet en hoe iemand contact opneemt. Dat bouwt Nuxio in:"),
     ("ul", ["Een ontwerp dat bij jouw zaak past en er op een telefoon goed uitziet",
             "Een contactformulier dat gewoon werkt",
             "SEO-basis, zodat je site goed vindbaar kan zijn in Google",
             "Op aanvraag een blog, boekingssysteem of webshop",
             "Onderhoud en hosting, als je dat wilt uitbesteden"]),
   ]),
   ("Zo werkt webdesign bij Nuxio", [
     ("ol", ["<b>Gesprek.</b> Je vertelt over je zaak en je klanten. Nog niets vastgelegd, nog niets betaald.",
             "<b>Offerte.</b> Binnen een werkdag ontvang je een offerte op maat. Betalen kan in twee delen: 50% vooraf, 50% bij oplevering.",
             "<b>Bouwen.</b> Je site wordt vanaf nul ontworpen en gebouwd.",
             "<b>Live.</b> Een compacte site staat binnen 5 dagen live."]),
     ("p", "Meer over het proces vind je op <a href=\"/website-laten-maken/\">website laten maken</a>."),
   ]),
   ("Contact opnemen", [
     ("p", "Vul het <a href=\"/#contact\">contactformulier</a> in of mail naar <a href=\"mailto:support@nuxio.nl\">support@nuxio.nl</a>. Je hoort binnen een werkdag van Max. Er staat geen telefoonnummer of bezoekadres op de site; contact loopt via het formulier of de mail."),
   ]),
  ],
  "faq": [
   ("Wie zit er achter Nuxio?", "Nuxio is van Max Paardekam, web developer uit Rotterdam. Hij studeert naast Nuxio Creative Software Development aan het Grafisch Lyceum Rotterdam."),
   ("Voor wie bouwt Nuxio websites?", "Voor lokale ondernemers, zoals restaurants en caf\u00e9s, kappers en beauty, sportclubs, fysiotherapeuten, tandartsen, lokale winkels, coaches en schoonheidsspecialisten."),
   ("Wat kost webdesign bij Nuxio?", "Nuxio werkt zonder prijslijst. Na een gesprek krijg je binnen een werkdag een offerte op maat. Betalen kan in twee delen: 50% vooraf en 50% bij oplevering."),
   ("Hoe neem ik contact op met Nuxio?", "Via het contactformulier op nuxio.nl of per mail naar support@nuxio.nl. Je krijgt binnen een werkdag reactie."),
  ],
 },
 {
  "path": "/website-laten-maken-zzp/",
  "title": "Website laten maken als zzp'er | Nuxio",
  "desc": "Website nodig als zzp'er? Nuxio bouwt een website op maat voor jouw zaak. Eerst een gesprek, binnen een werkdag een offerte, een compacte site live in 5 dagen.",
  "crumb": "Website laten maken als zzp'er",
  "kicker": "Voor zzp'ers",
  "h1": "Een website laten maken als zzp'er",
  "lead": "Als zzp'er ben jij je bedrijf. Je website moet daarom in een paar seconden laten zien wie je bent, wat je doet en hoe iemand je bereikt. Nuxio bouwt die website op maat, met alleen wat jij nodig hebt.",
  "service": "Websites op maat voor zzp'ers en lokale ondernemers",
  "sections": [
   ("Wat jouw website als zzp'er moet doen", [
     ("p", "Nieuwe klanten zoeken je op, soms nadat iemand je heeft aanbevolen. Wat ze dan vinden, bepaalt of ze contact opnemen. Een goede zzp-website heeft een paar dingen duidelijk op orde:"),
     ("ul", ["Wie je bent en wat je voor klanten doet",
             "Hoe iemand contact met je opneemt, bijvoorbeeld via een contactformulier",
             "Een uitstraling die bij jou en je werk past",
             "Een goede weergave op een telefoon, want veel mensen kijken daar"]),
   ]),
   ("Zo helpt Nuxio je als zzp'er", [
     ("ul", ["<b>Op maat, vanaf nul.</b> Jouw site wordt ontworpen en gebouwd in de stijl van jouw zaak.",
             "<b>Alleen wat je nodig hebt.</b> Je kiest zelf de onderdelen: pagina's, contactformulier, blog, boekingssysteem of webshop.",
             "<b>Snel live.</b> Een compacte site staat binnen 5 dagen live.",
             "<b>Direct contact met de bouwer.</b> Geen accountmanager en geen ticketsysteem.",
             "<b>Helder betalen.</b> Je krijgt eerst een offerte op papier en betaalt 50% vooraf en 50% bij oplevering."]),
   ]),
   ("Voor welke zzp'ers is dit geschikt?", [
     ("p", "Nuxio werkt voor lokale ondernemers, van kappers en beautyspecialisten tot coaches, fysiotherapeuten en winkeliers. Heb je een andere lokale zaak? Vertel het in het gesprek, dan kijk je samen of Nuxio bij je past."),
   ]),
   ("Wat kost het?", [
     ("p", "Er is geen prijslijst. Na een kort gesprek weet Max wat jij nodig hebt en krijg je binnen een werkdag een offerte op maat. Meer hierover lees je bij <a href=\"/betaalbare-website-laten-maken/\">een betaalbare website laten maken</a>."),
   ]),
   ("Hoe begin je?", [
     ("p", "Vul het <a href=\"/#contact\">contactformulier</a> in en vertel kort over je zaak. Je hoort binnen een werkdag van Max, zonder verplichting. Meer over het hele proces staat op <a href=\"/website-laten-maken/\">website laten maken</a>."),
   ]),
  ],
  "faq": [
   ("Kan ik een website laten maken als zzp'er?", "Ja. Nuxio bouwt websites voor lokale ondernemers, en een zzp'er met een eigen zaak hoort daar ook bij."),
   ("Hoe snel kan mijn website live?", "Een compacte website staat binnen 5 dagen live. Met een blog, boekingssysteem of webshop duurt het langer."),
   ("Moet ik alles vooraf betalen?", "Nee. Je betaalt in twee delen: 50% vooraf en 50% bij oplevering. Eerst krijg je een offerte, daarna beslis jij."),
   ("Kan Nuxio ook hosting en onderhoud regelen?", "Ja. Onderhoud en hosting kan Nuxio regelen. Wat er precies in zit, staat in de offerte."),
   ("Heb ik al content nodig voordat ik contact opneem?", "Nee. Je begint met een gesprek over je zaak en je klanten. Daar wordt samen bepaald wat de site nodig heeft."),
  ],
 },
 {
  "path": "/betaalbare-website-laten-maken/",
  "title": "Betaalbare website laten maken: zo werkt het | Nuxio",
  "desc": "Een betaalbare website op maat? Bij Nuxio betaal je voor wat jij nodig hebt: eerst een gesprek, binnen een werkdag een offerte en betalen in twee delen.",
  "crumb": "Betaalbare website laten maken",
  "kicker": "Eerlijke prijs",
  "h1": "Een betaalbare website laten maken, zonder verrassingen",
  "lead": "Betaalbaar betekent niet dat je minder krijgt. Het betekent dat je weet waar je voor betaalt. Bij Nuxio hangt er geen prijskaartje aan een pakket: je krijgt eerst een offerte op maat, en pas daarna beslis jij.",
  "service": "Websites op maat met een offerte op maat",
  "sections": [
   ("Waarom Nuxio geen prijslijst heeft", [
     ("p", "Een kapper heeft iets anders nodig dan een fysiotherapeut met een boekingssysteem. Een vast pakket betekent vaak dat je voor dingen betaalt die je niet gebruikt, of dat er iets ontbreekt dat je wel nodig hebt. Daarom praat Max eerst met je. Daarna krijg je een offerte die precies bij jouw site past."),
   ]),
   ("Zo houd je een website betaalbaar", [
     ("ul", ["<b>Kies alleen wat je nodig hebt.</b> Bij Nuxio bepaal je zelf de onderdelen, zoals pagina's, contactformulier, blog, boekingssysteem of webshop.",
             "<b>Begin compact.</b> Een compacte site staat binnen 5 dagen live. Uitbreiden met een blog, boekingssysteem of webshop kan als dat nodig is.",
             "<b>Vraag een offerte op papier.</b> Bij Nuxio staat daarin wat er gebouwd wordt, wanneer het live staat en wat het kost.",
             "<b>Betaal in twee delen.</b> 50% vooraf en 50% bij oplevering.",
             "<b>Praat met de bouwer.</b> Geen accountmanager of ticketsysteem tussen jou en de persoon die de site maakt."]),
   ]),
   ("Waar hangt de prijs van af?", [
     ("p", "Wat een website kost, hangt af van wat erin moet. Denk aan het aantal pagina's, een blog, een boekingssysteem of webshop, en of je onderhoud en hosting wilt uitbesteden. Dat komt allemaal in het gesprek aan bod. In de offerte zie je het terug."),
   ]),
   ("Waar je bij elke aanbieder op kunt letten", [
     ("p", "Wil je meerdere offertes vergelijken? Vraag dan altijd wat er precies in zit: ontwerp, aantal pagina's, mobiele weergave, domein, hosting en onderhoud. Zo vergelijk je echt hetzelfde. Bij Nuxio is elke site op maat gebouwd, vanaf nul."),
   ]),
   ("Aan de slag", [
     ("p", "Vertel via het <a href=\"/#contact\">contactformulier</a> kort over je zaak. Binnen een werkdag hoor je van Max. Er is geen verplichting, en je betaalt pas als je akkoord gaat met de offerte. Wil je eerst weten hoe het hele proces werkt? Lees <a href=\"/website-laten-maken/\">website laten maken</a>."),
   ]),
  ],
  "faq": [
   ("Wat kost een website bij Nuxio?", "Nuxio werkt niet met een prijslijst. Na een kort gesprek krijg je binnen een werkdag een offerte op maat, waarin staat wat er gebouwd wordt, wanneer het live staat en wat het kost."),
   ("Hoe betaal ik?", "In twee delen: 50% vooraf en 50% bij oplevering."),
   ("Zit er een verplichting aan het gesprek?", "Nee. In het eerste gesprek is nog niets vastgelegd en nog niets betaald."),
   ("Zijn hosting en onderhoud inbegrepen?", "Onderhoud en hosting kan Nuxio regelen. Wat er precies in zit, staat in de offerte."),
  ],
 },
]

def body_html(blocks):
    out = []
    for kind, val in blocks:
        if kind == "p":
            out.append("<p>%s</p>" % val)
        elif kind in ("ul", "ol"):
            out.append("<%s>%s</%s>" % (kind, "".join("<li>%s</li>" % i for i in val), kind))
    return "\n          ".join(out)

def jsonld(page):
    url = BASE + page["path"]
    graph = [
      {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": page["title"],
       "description": page["desc"], "inLanguage": "nl-NL",
       "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": ORG_ID},
       "breadcrumb": {"@id": url + "#breadcrumb"}},
      {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
         {"@type": "ListItem", "position": 1, "name": "Nuxio", "item": BASE + "/"},
         {"@type": "ListItem", "position": 2, "name": page["crumb"], "item": url}]},
      {"@type": "Service", "@id": url + "#service", "name": page["service"],
       "serviceType": "Webdesign en websiteontwikkeling", "provider": {"@id": ORG_ID}, "url": url,
       "audience": {"@type": "Audience", "audienceType": "Lokale ondernemers"}},
      {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
         {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in page["faq"]]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)

def render(page):
    url = BASE + page["path"]
    secs = "\n".join(
        '        <section class="blk">\n          <h2>%s</h2>\n          %s\n        </section>' % (E(h), body_html(b))
        for h, b in page["sections"])
    faq = "\n".join('            <details><summary>%s</summary><p>%s</p></details>' % (E(q), E(a)) for q, a in page["faq"])
    related = "\n            ".join('<li><a href="%s">%s</a></li>' % (u, E(t)) for u, t in LINKS if u != page["path"])
    t = E(page["title"], quote=True); d = E(page["desc"], quote=True)
    return f'''<!doctype html>
<html lang="nl">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{E(page["title"])}</title>
    <meta name="description" content="{d}" />
    <link rel="canonical" href="{url}" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="theme-color" content="#2A5C45" />
    <link rel="icon" href="/favicon.ico" sizes="any" />
    <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32" />
    <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="Nuxio" />
    <meta property="og:locale" content="nl_NL" />
    <meta property="og:title" content="{t}" />
    <meta property="og:description" content="{d}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="{BASE}/og-image.png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{t}" />
    <meta name="twitter:description" content="{d}" />
    <meta name="twitter:image" content="{BASE}/og-image.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Outfit:wght@500;600;700;800&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="/assets/landing.css" />
    <script type="application/ld+json">
{jsonld(page)}
    </script>
  </head>
  <body>
    <header class="nav">
      <div class="wrap nav-in">
        <a href="/" class="logo" aria-label="Nuxio home">{MARK}<span>Nuxio</span></a>
        <nav class="nav-links" aria-label="Hoofdnavigatie">
          <a class="link" href="/#werkwijze">Werkwijze</a>
          <a class="link" href="/#max">Over Max</a>
          <a class="btn" href="{CTA_URL}">Plan een gesprek</a>
        </nav>
      </div>
    </header>
    <main>
      <section class="hero">
        <div class="wrap">
          <nav class="crumbs" aria-label="Kruimelpad"><a href="/">Nuxio</a> <span aria-hidden="true">/</span> <span>{E(page["crumb"])}</span></nav>
          <span class="kicker">{E(page["kicker"])}</span>
          <h1>{E(page["h1"])}</h1>
          <p class="lead">{E(page["lead"])}</p>
          <div class="ctas">
            <a class="btn" href="{CTA_URL}">Plan een gesprek <span aria-hidden="true">&rarr;</span></a>
            <a class="btn ghost" href="/#werkwijze">Zo werkt het</a>
          </div>
          <p class="note">Offerte op maat binnen een werkdag. Een compacte site staat binnen 5 dagen live.</p>
        </div>
      </section>
      <div class="wrap prose">
{secs}
        <section class="blk" id="faq">
          <h2>Veelgestelde vragen</h2>
          <div class="faq">
{faq}
          </div>
        </section>
      </div>
      <section class="cta-band">
        <div class="wrap">
          <h2>Vertel over je zaak.</h2>
          <p>Binnen een werkdag hoor je van Max, en na jullie gesprek krijg je een offerte op maat.</p>
          <a class="btn" href="{CTA_URL}">Plan een gesprek <span aria-hidden="true">&rarr;</span></a>
        </div>
      </section>
    </main>
    <footer>
      <div class="wrap foot">
        <div>
          <a href="/" class="logo" aria-label="Nuxio home">{MARK}<span>Nuxio</span></a>
          <p>Websites op maat voor lokale ondernemers. Steen voor steen gebouwd.</p>
          <p class="kvk">KvK-nummer: 42247433</p>
        </div>
        <div>
          <h3>Meer over Nuxio</h3>
          <ul class="rel">
            <li><a href="/">Home</a></li>
            {related}
          </ul>
        </div>
        <div>
          <h3>Contact</h3>
          <ul class="rel">
            <li><a href="mailto:support@nuxio.nl">support@nuxio.nl</a></li>
            <li><a href="https://www.instagram.com/nuxio.nl/" rel="noopener">Instagram</a></li>
            <li><a href="https://www.facebook.com/profile.php?id=61597416925584" rel="noopener">Facebook</a></li>
          </ul>
        </div>
      </div>
      <div class="wrap foot-bottom"><span>&copy; 2026 Nuxio | Max Paardekam</span><span>Prijzen volgen in een offerte op maat.</span></div>
    </footer>
  </body>
</html>
'''

def write(path, text):
    full = os.path.join(ROOT, path.strip("/"))
    os.makedirs(full, exist_ok=True)
    with open(os.path.join(full, "index.html"), "w", encoding="utf-8") as f:
        f.write(text)

def sitemap():
    urls = [("/", "1.0")] + [(p["path"], "0.8") for p in PAGES]
    items = "\n".join(
        f"  <url>\n    <loc>{BASE}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{pr}</priority>\n  </url>" for u, pr in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n'

if __name__ == "__main__":
    for p in PAGES:
        write(p["path"], render(p))
        print("geschreven:", p["path"])
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap())
    print("sitemap.xml geschreven")
