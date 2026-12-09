#!/usr/bin/env python3
"""Baut die statischen Seiten der SMBL-Website aus Fragmenten (Kopf, Fuß, Inhalt).

Inhalt ändern: _build/pages/<seite>.html bearbeiten, dann `python3 _build/build.py` im Repo ausführen.
Kopf/Navigation/Footer stehen hier in build.py. Ordner mit _ liefert GitHub Pages nicht aus."""
import pathlib, re, sys
SRC = pathlib.Path(__file__).parent / 'pages'
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://www.smblmedia.com/'

NAV = [('fahrschulen.html', 'Fahrschulen', 'fahrschulen'), ('index.html#leistungen', 'Leistungen', 'leistungen'),
       ('index.html#arbeiten', 'Arbeiten', 'arbeiten'), ('ueber-uns.html', 'Über SMBL', 'ueber'), ('index.html#kontakt', 'Kontakt', 'kontakt')]

def header(active, cta_href, cta_text, sub=''):
    cur = ' aria-current="page"'
    links = ''.join(f'<a href="{h}"{cur if k == active else ""}>{t}</a>' for h, t, k in NAV)
    subtag = f'<small>{sub}</small>' if sub else ''
    return f'''<a class="skip" href="#main">Zum Inhalt</a>
<header class="hdr">
  <div class="wrap hdr__in">
    <a class="brand" href="index.html" aria-label="SMBL Startseite"><span class="rec" aria-hidden="true"></span>SMBL{subtag}</a>
    <nav class="nav" aria-label="Hauptnavigation">{links}<a class="nav__cta" href="{cta_href}">{cta_text} →</a></nav>
    <a class="btn btn--sm" href="{cta_href}">{cta_text} <span class="arr" aria-hidden="true">→</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-label="Menü öffnen">Menü</button>
  </div>
</header>'''

FOOTER = '''<footer class="ftr">
  <div class="wrap">
    <div class="ftr__top">
      <div>
        <p class="ftr__claim">Marketing aus Bayreuth. Gemessen in Anfragen.</p>
        <a class="btn btn--paper btn--sm" href="index.html#kontakt">Erstgespräch <span class="arr" aria-hidden="true">→</span></a>
      </div>
      <div>
        <h2>Leistungen</h2>
        <ul>
          <li><a href="fahrschulen.html">Fahrschulen</a></li>
          <li><a href="index.html#u-lokal">Lokale Unternehmen</a></li>
          <li><a href="index.html#u-ads">Ads und Funnel</a></li>
          <li><a href="index.html#u-schnitt">Videoschnitt</a></li>
          <li><a href="index.html#u-ki">KI im Arbeitsalltag</a></li>
        </ul>
      </div>
      <div>
        <h2>Für Fahrschulen</h2>
        <ul>
          <li><a href="testwoche.html">Kostenlose Testwoche</a></li>
          <li><a href="reform-check.html">Reform-Check 2027</a></li>
          <li><a href="fahrschulen.html#recht">Datenschutz im Auto</a></li>
          <li><a href="fahrschulen.html#faq">Häufige Fragen</a></li>
        </ul>
      </div>
      <div>
        <h2>SMBL</h2>
        <ul>
          <li><a href="ueber-uns.html">Über SMBL</a></li>
          <li><a href="mailto:info@smblmedia.com">info@smblmedia.com</a></li>
          <li><a href="impressum.html">Impressum</a></li>
          <li><a href="datenschutz.html">Datenschutz</a></li>
        </ul>
      </div>
    </div>
    <p class="ftr__word" aria-hidden="true">SMBL<span class="rec"></span></p>
    <div class="ftr__bot">
      <span>© <span data-year>2026</span> SMBL · Jan-Herbert Linz</span>
      <span>Bayreuth, <span data-clock>--:--</span> Uhr · Oberfranken, Oberpfalz und remote</span>
    </div>
  </div>
</footer>'''

def head(title, desc, path, og='assets/og-image.jpg', noindex=False, extra=''):
    url = BASE + ('' if path == 'index.html' else path)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ''
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="SMBL">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4F2EE">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/Satoshi-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
{extra}</head>'''

def build():
    for frag in sorted(SRC.glob('*.html')):
        txt = frag.read_text()
        meta = dict(re.findall(r'^@(\w+):\s*(.*)$', txt.split('---', 1)[0], re.M))
        body = txt.split('---', 1)[1].strip()
        page = frag.name
        h = head(meta['title'], meta['desc'], page, meta.get('og', 'assets/og-image.jpg'), meta.get('noindex') == '1', meta.get('extra', '').replace('\\n', '\n'))
        hdr = header(meta.get('active', ''), meta.get('cta_href', 'index.html#kontakt'), meta.get('cta_text', 'Erstgespräch'), meta.get('sub', ''))
        cls = f' class="{meta["bodyclass"]}"' if meta.get('bodyclass') else ''
        html = f'{h}\n<body{cls}>\n{hdr}\n<main id="main">\n{body}\n</main>\n{FOOTER}\n<script src="assets/site.js" defer></script>\n</body>\n</html>\n'
        if page == '404.html':
            html = html.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/').replace('href="index.html', 'href="/index.html').replace('href="fahrschulen.html', 'href="/fahrschulen.html').replace('href="testwoche.html', 'href="/testwoche.html').replace('href="reform-check.html', 'href="/reform-check.html').replace('href="ueber-uns.html', 'href="/ueber-uns.html').replace('href="impressum.html', 'href="/impressum.html').replace('href="datenschutz.html', 'href="/datenschutz.html')
        (OUT / page).write_text(html)
        print('built', page, len(html))

if __name__ == '__main__':
    build()
