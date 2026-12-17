#!/usr/bin/env python3
"""Bouwt de foutpagina's van nuxio.nl (400.html ... 504.html) in de v2-huisstijl.

Elke pagina is volledig op zichzelf (inline CSS + JS), zodat hij ook werkt als de rest
van de site of een serverfunctie het niet doet. De foutcode wordt opgebouwd uit
afgeschuinde stenen, net als de muur op de homepage.

Vercel:
- 404.html wordt op elk plan automatisch getoond voor onbekende URL's.
- 5xx-pagina's (500/502/503/504.html) gebruikt Vercel alleen automatisch op Enterprise.
- ::vercel:REQUEST_ID:: wordt door Vercel ingevuld; staat de token er nog letterlijk,
  dan verbergt de pagina die regel.

Draaien: python3 scripts/build_errors.py  (vanuit de repo-root)
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# kind: "client" = probleem met de link/het verzoek, "server" = probleem aan onze kant
PAGES = {
    400: dict(kind="client", retry=False,
        nl=("Ongeldig verzoek", "Deze steen past niet.", "De server begreep je verzoek niet. Meestal zit er een fout in de link of is een formulier maar half verstuurd. Probeer het opnieuw vanaf de homepage."),
        en=("Bad request", "This brick doesn't fit.", "The server couldn't understand your request. Usually the link contains an error or a form was only partly sent. Try again from the homepage.")),
    401: dict(kind="client", retry=False,
        nl=("Niet ingelogd", "Eerst even inloggen.", "Voor deze pagina moet je ingelogd zijn. Heb je een link van Nuxio gekregen en kom je er niet in? Mail ons, dan kijken we mee."),
        en=("Unauthorized", "Please sign in first.", "You need to be signed in to see this page. Got a link from Nuxio and can't get in? Send us an email and we'll take a look.")),
    403: dict(kind="client", retry=False,
        nl=("Geen toegang", "Deze ruimte is niet openbaar.", "Je hebt geen toegang tot deze pagina. Denk je dat dit niet klopt? Mail ons met de link die je probeerde te openen."),
        en=("Forbidden", "This room isn't open to the public.", "You don't have access to this page. Think that's a mistake? Email us the link you tried to open.")),
    404: dict(kind="client", retry=False,
        nl=("Pagina niet gevonden", "Deze steen ontbreekt.", "De pagina die je zoekt bestaat niet (meer) of is verplaatst. Misschien zit er een tikfout in het adres. Hieronder vind je de weg terug."),
        en=("Page not found", "This brick is missing.", "The page you're looking for doesn't exist (anymore) or has moved. Maybe there's a typo in the address. Here's the way back.")),
    405: dict(kind="client", retry=False,
        nl=("Methode niet toegestaan", "Zo gaat deze deur niet open.", "Deze pagina werkt niet op de manier waarop hij werd aangeroepen. Ga terug naar de homepage en probeer het daar opnieuw."),
        en=("Method not allowed", "This door doesn't open that way.", "This page doesn't work the way it was requested. Head back to the homepage and try again from there.")),
    408: dict(kind="client", retry=True,
        nl=("Time-out", "Dat duurde te lang.", "Het verzoek kwam niet op tijd binnen. Vaak ligt het aan een trage of wegvallende verbinding. Probeer het nog een keer."),
        en=("Request timeout", "That took too long.", "The request didn't arrive in time, often because of a slow or dropped connection. Please try again.")),
    410: dict(kind="client", retry=False,
        nl=("Pagina verwijderd", "Deze steen is eruit gehaald.", "Deze pagina is bewust weggehaald en komt niet meer terug. Op de homepage lees je wat Nuxio nu doet."),
        en=("Gone", "This brick has been removed.", "This page was removed on purpose and won't be coming back. The homepage shows what Nuxio does today.")),
    429: dict(kind="client", retry=True,
        nl=("Te veel verzoeken", "Even rustig aan.", "Er kwamen in korte tijd te veel verzoeken binnen. Wacht een minuutje en probeer het dan opnieuw."),
        en=("Too many requests", "Easy does it.", "Too many requests came in within a short time. Wait a minute, then try again.")),
    500: dict(kind="server", retry=True,
        nl=("Serverfout", "Er ging iets mis aan onze kant.", "Het ligt niet aan jou. Er ging iets fout op de server. Probeer het over een paar minuten opnieuw. Blijft het gebeuren, mail ons dan."),
        en=("Server error", "Something broke on our side.", "It's not you. Something went wrong on the server. Try again in a few minutes. If it keeps happening, send us an email.")),
    502: dict(kind="server", retry=True,
        nl=("Slechte gateway", "De verbinding haperde.", "Een van de servers achter de site gaf geen goed antwoord. Meestal is dit binnen een paar minuten opgelost. Probeer het zo opnieuw."),
        en=("Bad gateway", "The connection stumbled.", "One of the servers behind the site didn't give a proper answer. This usually clears up within a few minutes. Please try again shortly.")),
    503: dict(kind="server", retry=True,
        nl=("Tijdelijk niet beschikbaar", "We zijn even aan het metselen.", "De site is tijdelijk niet bereikbaar, bijvoorbeeld door onderhoud of drukte. Kom over een paar minuten terug."),
        en=("Service unavailable", "We're laying a few bricks.", "The site is temporarily unavailable, for example because of maintenance or heavy traffic. Please check back in a few minutes.")),
    504: dict(kind="server", retry=True,
        nl=("Gateway time-out", "De server reageerde niet op tijd.", "Het antwoord van de server bleef te lang uit. Probeer het opnieuw. Blijft het gebeuren, mail ons dan."),
        en=("Gateway timeout", "The server didn't answer in time.", "The server took too long to respond. Please try again. If it keeps happening, send us an email.")),
}

COMMON = {
    "nl": {"q": "Vragen of blijft het misgaan? Mail", "code": "Foutcode", "home": "Naar de homepage", "retry": "Probeer opnieuw", "mail": "Mail support@nuxio.nl",
           "links": "Misschien zocht je", "l.werk": "Werkwijze", "l.max": "Over Max", "l.contact": "Contact",
           "l.wlm": "Website laten maken", "l.rdam": "Webdesign Rotterdam", "ref": "Referentie voor support:",
           "tag": "Websites op maat voor lokale ondernemers. Steen voor steen gebouwd."},
    "en": {"q": "Questions, or does it keep happening? Email", "code": "Error code", "home": "Go to the homepage", "retry": "Try again", "mail": "Email support@nuxio.nl",
           "links": "Maybe you were looking for", "l.werk": "How we work", "l.max": "About Max", "l.contact": "Contact",
           "l.wlm": "Website laten maken (NL)", "l.rdam": "Webdesign Rotterdam (NL)", "ref": "Reference for support:",
           "tag": "Custom websites for local businesses. Built brick by brick."},
}

LOGO = ('<svg viewBox="110 180 590 415" aria-hidden="true"><polygon points="265,192 390,192 243,583 122,583" fill="#2A5C45"/>'
        '<polygon points="400,228 483,383 428,527 343,375" fill="#2A5C45"/><polygon points="567,192 688,192 548,583 428,583" fill="#2A5C45"/></svg>')

CSS = """
:root{--green:#2a5c45;--green-deep:#1e4534;--green-light:#3a7a5c;--cream:#f7f5f0;--ink:#161a17;--muted:#5f6661;--line:rgba(22,26,23,.12);--display:"Outfit",system-ui,sans-serif;--body:"Figtree",system-ui,sans-serif;--pad:clamp(20px,5vw,64px);--ease-out:cubic-bezier(.23,1,.32,1)}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;min-height:100vh;min-height:100dvh;display:flex;flex-direction:column;background:var(--cream);color:var(--ink);font:400 17px/1.6 var(--body);-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:var(--green)}
:focus-visible{outline:2px solid var(--green);outline-offset:3px}
.wrap{width:100%;max-width:1240px;margin:0 auto;padding:0 var(--pad)}
.nav{border-bottom:1px solid var(--line)}
.nav-in{display:flex;align-items:center;justify-content:space-between;height:72px;gap:24px}
.logo{display:inline-flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink)}
.logo svg{width:34px;height:24px}
.logo span{font:800 24px var(--display);letter-spacing:-.03em}
.lang{display:flex;gap:4px;padding:4px;border-radius:6px;box-shadow:inset 0 0 0 1px var(--line)}
.lang button{all:unset;cursor:pointer;font:600 13px var(--display);padding:6px 10px;border-radius:4px;color:var(--muted);transition:background-color 160ms ease,color 160ms ease}
.lang button.active{background:var(--green);color:#fff}
.lang button:focus-visible{outline:2px solid var(--green);outline-offset:2px}
main{flex:1;display:flex;align-items:center;padding:clamp(40px,7vw,96px) 0}
.grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(32px,6vw,96px);align-items:center}
.kicker{display:inline-flex;align-items:center;gap:10px;font:600 15px var(--display);color:var(--green);margin-bottom:20px}
.kicker b{display:inline-block;padding:3px 9px;border-radius:3px;background:var(--green);color:#fff;font-weight:700;letter-spacing:.02em}
h1{font:800 clamp(38px,5.4vw,72px)/1.02 var(--display);letter-spacing:-.03em;margin:0;text-wrap:balance}
.lead{margin:24px 0 0;font-size:clamp(17px,1.5vw,20px);max-width:540px;text-wrap:pretty}
.ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 24px;font:700 16px var(--display);text-decoration:none;border:0;border-radius:4px;cursor:pointer;background:var(--green);color:#fff;box-shadow:inset 0 3px 0 rgba(255,255,255,.18),inset 3px 0 0 rgba(255,255,255,.08),inset 0 -4px 0 rgba(0,0,0,.28),inset -3px 0 0 rgba(0,0,0,.16);transition:transform 160ms ease,background-color 200ms ease}
.btn .arrow{transition:transform 200ms var(--ease-out)}
.btn:active{transform:scale(.97)}
.btn.ghost{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 2px var(--line)}
@media (hover:hover) and (pointer:fine){.btn:hover{background:var(--green-deep)}.btn:hover .arrow{transform:translateX(4px)}.btn.ghost:hover{background:transparent;box-shadow:inset 0 0 0 2px var(--ink)}}
.mail{margin:18px 0 0;font-size:15px;color:var(--muted)}
.mail a{font-weight:600}
.links{margin-top:40px;padding-top:22px;border-top:1px solid var(--line);max-width:540px}
.links h2{font:600 13px/1 var(--body);color:var(--muted);letter-spacing:.02em;margin:0 0 12px}
.links ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px 22px}
.links a{font-weight:600;color:var(--ink);text-decoration:none;border-bottom:2px solid transparent;transition:border-color 160ms ease,color 160ms ease}
@media (hover:hover) and (pointer:fine){.links a:hover{color:var(--green);border-color:var(--green)}}
.ref{margin-top:26px;font-size:14px;color:var(--muted)}
.ref code{font:500 13px ui-monospace,SFMono-Regular,Menlo,monospace;background:rgba(22,26,23,.06);padding:2px 6px;border-radius:3px;word-break:break-all}
.art{position:relative}
.art svg{display:block;width:100%;height:auto;overflow:visible}
.b{opacity:0;transform:translateY(-30px);transition:opacity 380ms ease,transform 620ms var(--ease-out)}
.laid .b{opacity:1;transform:none}
.slot{fill:none;stroke:rgba(22,26,23,.28);stroke-width:2;stroke-dasharray:5 5}
.server .slot{animation:wait 1.6s ease-in-out infinite}
@keyframes wait{50%{stroke:rgba(42,92,69,.7)}}
.fallen{opacity:0;transition:opacity 300ms ease,transform 700ms cubic-bezier(.34,1.3,.64,1)}
.laid .fallen{opacity:1}
.ground{stroke:var(--line);stroke-width:2}
footer{padding:22px 0 26px;border-top:1px solid var(--line);font-size:14px;color:var(--muted)}
.foot{display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px}
footer a{color:var(--muted)}
@media (max-width:900px){.grid{grid-template-columns:1fr}.art{order:-1;max-width:520px}main{align-items:flex-start}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}.b{opacity:1;transform:none}}
"""

JS = r"""
(function(){
  var P = __DATA__;
  var C = __COMMON__;
  /* taal: zelfde voorkeur als de homepage */
  var lang = "nl";
  try { lang = localStorage.getItem("nuxio-lang") || "nl"; } catch (e) {}
  if (lang !== "en") lang = "nl";
  function setLang(l){
    lang = l;
    try { localStorage.setItem("nuxio-lang", l); } catch (e) {}
    document.documentElement.lang = l;
    var d = P[l], c = C[l];
    document.title = P.code + ": " + d[0].toLowerCase() + " | Nuxio";
    document.querySelectorAll("[data-t]").forEach(function(el){
      var k = el.getAttribute("data-t");
      var v = k === "name" ? d[0] : k === "title" ? d[1] : k === "lead" ? d[2] : c[k];
      if (v != null) el.textContent = v;
    });
    document.querySelectorAll("[data-lang]").forEach(function(b){
      var on = b.getAttribute("data-lang") === l;
      b.classList.toggle("active", on);
      b.setAttribute("aria-pressed", on);
    });
  }
  document.querySelectorAll("[data-lang]").forEach(function(b){ b.addEventListener("click", function(){ setLang(b.getAttribute("data-lang")); }); });
  setLang(lang);
  document.querySelectorAll("[data-retry]").forEach(function(b){ b.addEventListener("click", function(){ location.reload(); }); });
  /* Vercel vult de referentie alleen in bij echte platformfouten */
  var ref = document.querySelector("[data-ref]");
  if (ref && ref.textContent.indexOf("::vercel:") !== -1) ref.remove();

  /* ---- foutcode opgebouwd uit afgeschuinde stenen (zelfde geometrie als de homepage) ---- */
  var NS = "http://www.w3.org/2000/svg";
  var FONT = {
    "0":["111","101","101","101","111"], "1":["010","110","010","010","111"], "2":["111","001","111","100","111"],
    "3":["111","001","111","001","111"], "4":["101","101","111","001","001"], "5":["111","100","111","001","111"],
    "6":["111","100","111","101","111"], "7":["111","001","001","001","001"], "8":["111","101","111","101","111"],
    "9":["111","101","111","001","111"]
  };
  var FACES = ["#2A5C45","#2D6149","#285842","#2F654C"];
  function norm(x,y){ var l = Math.hypot(x,y) || 1; return [x/l, y/l]; }
  var LIGHT = norm(-0.55,-0.83);
  function hex(h){ return [1,3,5].map(function(i){ return parseInt(h.slice(i,i+2),16); }); }
  function mix(a,b,t){ return "rgb(" + a.map(function(v,i){ return Math.round(v + (b[i]-v)*t); }).join(",") + ")"; }
  function shade(face,t){ var f = hex(face); return t >= 0 ? mix(f,[255,255,255],t*0.3) : mix(f,[0,0,0],-t*0.42); }
  function inset(pts,d){
    var n = pts.length, lines = [], inner = [], i;
    for (i = 0; i < n; i++) {
      var a = pts[i], b = pts[(i+1)%n], nn = norm(-(b[1]-a[1]), b[0]-a[0]);
      lines.push([[a[0]+nn[0]*d, a[1]+nn[1]*d], [b[0]-a[0], b[1]-a[1]], [-nn[0], -nn[1]]]);
    }
    for (i = 0; i < n; i++) {
      var L1 = lines[(i-1+n)%n], L2 = lines[i], p = L1[0], r = L1[1], q = L2[0], s = L2[1];
      var den = r[0]*s[1] - r[1]*s[0], t = ((q[0]-p[0])*s[1] - (q[1]-p[1])*s[0]) / den;
      inner.push([p[0]+r[0]*t, p[1]+r[1]*t]);
    }
    return { inner: inner, normals: lines.map(function(l){ return l[2]; }) };
  }
  function poly(pts, fill, cls){
    var el = document.createElementNS(NS, "polygon");
    el.setAttribute("points", pts.map(function(p){ return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" "));
    if (fill) el.setAttribute("fill", fill);
    if (cls) el.setAttribute("class", cls);
    return el;
  }
  function brick(pts, d, face){
    var g = document.createElementNS(NS, "g"), ins = inset(pts,d), n = pts.length;
    for (var i = 0; i < n; i++) {
      var j = (i+1)%n, t = ins.normals[i][0]*LIGHT[0] + ins.normals[i][1]*LIGHT[1];
      g.appendChild(poly([pts[i], pts[j], ins.inner[j], ins.inner[i]], shade(face,t)));
    }
    g.appendChild(poly(ins.inner, face));
    return g;
  }
  function hash(i){ var x = Math.sin(i*127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  var svg = document.getElementById("codeWall");
  var digits = String(P.code).split("");
  var BW = 40, BH = 32, G = 5, S = BH * 0.3, ROWS = 5;
  var colW = BW + G, digitGap = colW * 1.1;
  var lean = S + G * 0.3;                       /* elke rij schuift op, zoals de muur op de homepage */
  var totalW = digits.length * 3 * colW - G + (digits.length - 1) * digitGap + (ROWS - 1) * lean + S;
  var wallH = ROWS * BH + (ROWS - 1) * G;
  var groundY = wallH + 48;
  var H = groundY + 8;
  svg.setAttribute("viewBox", "-4 -40 " + (totalW + 8) + " " + (H + 44));

  var cells = [];
  digits.forEach(function(ch, di){
    var rows = FONT[ch];
    rows.forEach(function(row, r){
      row.split("").forEach(function(on, c){
        if (on !== "1") return;
        var x = di * (3 * colW + digitGap) + c * colW + (ROWS - 1 - r) * lean;
        var y = r * (BH + G);
        cells.push({ di: di, r: r, c: c, pts: [[x+S,y],[x+BW+S,y],[x+BW,y+BH],[x,y+BH]] });
      });
    });
  });

  /* welke stenen ontbreken: 4xx = 1 steen gevallen, 5xx = een paar stenen 'nog te leggen' */
  var missing = {};
  if (P.kind === "client") {
    var last = cells.filter(function(k){ return k.di === digits.length - 1 && k.r === 0; });
    var pick = last[last.length - 1];
    missing[cells.indexOf(pick)] = "fallen";
  } else {
    [0.18, 0.55, 0.86].forEach(function(f){ missing[Math.floor(f * cells.length)] = "slot"; });
  }

  var order = 0;
  /* onderste rij eerst leggen, net als metselen */
  var seq = cells.map(function(k,i){ return i; }).sort(function(a,b){ return cells[b].r - cells[a].r || cells[a].pts[0][0] - cells[b].pts[0][0]; });
  seq.forEach(function(i){
    var k = cells[i];
    if (missing[i]) { svg.appendChild(poly(k.pts, null, "slot")); return; }
    var g = brick(k.pts, 5, FACES[Math.floor(hash(i*31 + k.r) * FACES.length)]);
    g.setAttribute("class", "b");
    g.style.transitionDelay = (order++ * 38) + "ms";
    svg.appendChild(g);
  });

  var ground = document.createElementNS(NS, "line");
  ground.setAttribute("x1", 0); ground.setAttribute("x2", totalW); ground.setAttribute("y1", groundY); ground.setAttribute("y2", groundY);
  ground.setAttribute("class", "ground");
  svg.insertBefore(ground, svg.firstChild);

  Object.keys(missing).forEach(function(i){
    if (missing[i] !== "fallen") return;
    var k = cells[i];
    /* de gevallen steen ligt scheef op de grond, onder zijn lege plek */
    var cx = k.pts[3][0] - BW * 0.7, w = BW, h = BH, y = groundY - h;
    var pts = [[cx + S, y], [cx + w + S, y], [cx + w, groundY], [cx, groundY]];
    var holder = document.createElementNS(NS, "g");
    holder.setAttribute("class", "fallen");
    var b = brick(pts, 5, "#3A7A5C");
    holder.appendChild(b);
    holder.style.transform = "translateY(-" + (groundY - k.pts[0][1]) + "px)";
    holder.style.transitionDelay = (order * 38 + 260) + "ms";
    svg.appendChild(holder);
    setTimeout(function(){ holder.style.transform = "none"; }, 40);
  });

  if (P.kind === "server") svg.parentNode.classList.add("server");
  svg.getBoundingClientRect(); setTimeout(function(){ svg.classList.add("laid"); }, 40);
})();
"""


def page(code, cfg):
    nl, en = cfg["nl"], cfg["en"]
    c = COMMON["nl"]
    e = html.escape
    retry = f'<button class="btn" type="button" data-retry><span data-t="retry">{c["retry"]}</span><span class="arrow" aria-hidden="true">&#8635;</span></button>' if cfg["retry"] else ""
    home_cls = "btn ghost" if cfg["retry"] else "btn"
    links = ""
    if code in (404, 410, 400):
        links = f"""
          <nav class="links" aria-labelledby="lk">
            <h2 id="lk" data-t="links">{c["links"]}</h2>
            <ul>
              <li><a href="/#werkwijze" data-t="l.werk">{c["l.werk"]}</a></li>
              <li><a href="/#max" data-t="l.max">{c["l.max"]}</a></li>
              <li><a href="/#contact" data-t="l.contact">{c["l.contact"]}</a></li>
              <li><a href="/website-laten-maken/" data-t="l.wlm">{c["l.wlm"]}</a></li>
              <li><a href="/webdesign-rotterdam/" data-t="l.rdam">{c["l.rdam"]}</a></li>
            </ul>
          </nav>"""
    ref = ""
    if cfg["kind"] == "server":
        ref = f'<p class="ref" data-ref><span data-t="ref">{c["ref"]}</span> <code>::vercel:REQUEST_ID::</code></p>'
    data = {"code": code, "kind": cfg["kind"], "nl": list(nl), "en": list(en)}
    js = JS.replace("__DATA__", json.dumps(data, ensure_ascii=False)).replace("__COMMON__", json.dumps(COMMON, ensure_ascii=False))
    return f"""<!doctype html>
<html lang="nl">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{code}: {e(nl[0].lower())} | Nuxio</title>
    <meta name="robots" content="noindex" />
    <meta name="description" content="{e(nl[2])}" />
    <meta name="theme-color" content="#2A5C45" />
    <link rel="icon" href="/favicon.ico" sizes="any" />
    <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32" />
    <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Outfit:wght@500;600;700;800&display=swap" rel="stylesheet" />
    <style>{CSS}</style>
  </head>
  <body>
    <header class="nav">
      <div class="wrap nav-in">
        <a href="/" class="logo" aria-label="Nuxio home">{LOGO}<span>Nuxio</span></a>
        <div class="lang" role="group" aria-label="Taal / Language">
          <button type="button" data-lang="nl" class="active" aria-pressed="true">NL</button>
          <button type="button" data-lang="en" aria-pressed="false">EN</button>
        </div>
      </div>
    </header>
    <main>
      <div class="wrap grid">
        <div>
          <p class="kicker"><span data-t="code">{c["code"]}</span> <b>{code}</b> <span data-t="name">{e(nl[0])}</span></p>
          <h1 data-t="title">{e(nl[1])}</h1>
          <p class="lead" data-t="lead">{e(nl[2])}</p>
          <div class="ctas">
            {retry}
            <a class="{home_cls}" href="/"><span data-t="home">{c["home"]}</span><span class="arrow" aria-hidden="true">&rarr;</span></a>
          </div>
          <p class="mail"><span data-t="q">{c["q"]}</span> <a href="mailto:support@nuxio.nl">support@nuxio.nl</a></p>{links}
          {ref}
        </div>
        <div class="art" aria-hidden="true"><svg id="codeWall"></svg></div>
      </div>
    </main>
    <footer>
      <div class="wrap foot"><span>&copy; 2026 Nuxio | Max Paardekam</span><span data-t="tag">{c["tag"]}</span></div>
    </footer>
    <script>{js}</script>
  </body>
</html>
"""


if __name__ == "__main__":
    for code, cfg in PAGES.items():
        out = "\n".join(l.rstrip() for l in page(code, cfg).split("\n"))
        (ROOT / f"{code}.html").write_text(out, encoding="utf-8")
        print("geschreven:", f"{code}.html")
