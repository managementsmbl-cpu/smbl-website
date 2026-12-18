#!/usr/bin/env python3
"""Baut die statischen Seiten der SMBL-Website aus Fragmenten (Kopf, Fuß, Inhalt).

Inhalt ändern: _build/pages/<seite>.html bearbeiten, dann `python3 _build/build.py` im Repo ausführen.
Kopf/Navigation/Footer stehen hier in build.py. Ordner mit _ liefert GitHub Pages nicht aus.

Platzhalter in den Seiten-Quellen:
  <!--STD:name-->            Markiert eine Standard-Entscheidung (Liste in GOLIVE.md). Wird beim Bauen entfernt.
  <!--FOTO:datei|Alt-Text--> Direkt vor <div class="frame__ph">…</div>. Liegt assets/fotos/<datei>.jpg im Repo,
                             ersetzt der Build den Platzhalter durch das Foto. Sonst bleibt der Platzhalter.
  <!--REFORM-CHECK-->        Fügt den Selbst-Check ein (Punkte aus _build/reform-check-data.json,
                             aktualisieren mit `node _build/sync-reform-check.mjs`)."""
import html as H, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(__file__).parent / 'pages'
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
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
    <nav class="nav" id="nav" aria-label="Hauptnavigation">{links}<a class="nav__cta" href="{cta_href}">{cta_text} →</a></nav>
    <a class="btn btn--sm" href="{cta_href}">{cta_text} <span class="arr" aria-hidden="true">→</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menü</button>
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
      <span>© <span data-year>2026</span> SMBL · Bayreuth</span>
      <span>Bayreuth, <span data-clock>--:--</span> Uhr · Oberfranken, Oberpfalz und remote</span>
    </div>
  </div>
</footer>'''

def head(title, desc, path, og='assets/og-image.jpg', noindex=False, extra=''):
    url = BASE + ('' if path == 'index.html' else path)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ''
    og_alt = 'SMBL Fahrschulen: Mehr Fahrschüler. Und endlich wieder Fahrlehrer.' if 'fahrschulen' in og else 'SMBL: Wir machen Unternehmen in ihrer Stadt bekannt.'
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
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4F2EE">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/Satoshi-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/Inter-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
{extra}</head>'''

# ---------- Reform-Check (Selbst-Check) ----------
def reform_check():
    data = json.loads((pathlib.Path(__file__).parent / 'reform-check-data.json').read_text())
    e = H.escape
    areas = ''
    for n, a in enumerate(data['areas'], 1):
        items = ''.join(f'<label class="rc__item"><input type="checkbox" value="{a["k"]}{i}"><span>{e(it["check"])}</span></label>'
                        for i, it in enumerate(a['items']))
        areas += (f'<fieldset class="rc__area"><legend><span><span class="rc__n">{n:02d}</span>{e(a["n"])}</span>'
                  f'<b class="num" data-rc-area="{a["k"]}">0 / 25</b></legend>{items}</fieldset>\n')
    bars = ''.join(f'<div class="score__row"><span>{e(a["n"])}</span><span class="num" data-rc-area="{a["k"]}">0 / 25</span>'
                   f'<span class="score__bar"><i data-rc-bar="{a["k"]}" style="width:0"></i></span></div>' for a in data['areas'])
    fixes = {f'{a["k"]}{i}': [it['fix'], it['text']] for a in data['areas'] for i, it in enumerate(a['items'])}
    js = json.dumps({'prio': data['prio'], 'fixes': fixes}, ensure_ascii=False).replace('</', '<\\/')
    return f'''<div class="rc" data-rc>
  <div class="rc__list">
    <p class="rc__how">Haken Sie an, was für Ihre Fahrschule heute schon stimmt. Im Zweifel: kein Haken.</p>
{areas}    <a class="rc__mini" href="#rc-h"><span>Ihr Score</span><b class="num"><span data-rc-total>0</span> / 100</b><span>Ergebnis ↓</span></a>
  </div>
  <div class="rc__side">
    <div class="report rc__res" aria-labelledby="rc-h">
      <div class="report__h"><h3 class="rc__h" id="rc-h">Ihr Ergebnis</h3><span>Rechnet sofort mit</span></div>
      <div class="score">
        {bars}
        <div class="score__total"><span>Gesamt</span><b><span data-rc-total>0</span><small> / 100</small></b></div>
      </div>
      <p class="rc__verdict" data-rc-verdict aria-live="polite">Noch kein Haken gesetzt. Ihr Ergebnis erscheint hier, sobald Sie loslegen.</p>
      <div class="rc__fixes" data-rc-fixes hidden>
        <h4>Ihre drei größten Hebel</h4>
        <ol data-rc-fixlist></ol>
        <p class="report__note">Alles davon können Sie selbst umsetzen. Nichts wird gespeichert oder verschickt, solange Sie unten nichts absenden.</p>
      </div>
    </div>
    <details class="box rc__pdf" id="rc-pdf">
      <summary><span><b>Bericht als PDF per Mail</b> Optional. Mit drei Reel-Ideen für Ihren Ort.</span><span class="rc__plus" aria-hidden="true">+</span></summary>
      <form class="form" data-mailto="info@smblmedia.com" data-subject="Reform-Check 2027: Bericht als PDF" data-source="Reform-Check (Selbst-Check)" novalidate>
        <p class="rc__pdftext">Wir gleichen Ihre Häkchen kurz mit Ihren öffentlichen Profilen ab und schicken Ihnen den Bericht innerhalb von zwei Werktagen. Nur diesen Bericht, keinen Newsletter.</p>
        <div class="row2">
          <label class="field"><span>Ihr Name</span><input class="input" name="name" autocomplete="name" required data-label="Name"></label>
          <label class="field"><span>E-Mail für den Bericht</span><input class="input" type="email" name="email" autocomplete="email" required data-label="E-Mail"></label>
        </div>
        <div class="row2">
          <label class="field"><span>Fahrschule</span><input class="input" name="fahrschule" autocomplete="organization" required data-label="Fahrschule"></label>
          <label class="field"><span>Ort</span><input class="input" name="ort" autocomplete="address-level2" required data-label="Ort"></label>
        </div>
        <input type="hidden" name="score" data-label="Score" data-rc-out="score">
        <input type="hidden" name="bereiche" data-label="Bereiche" data-rc-out="areas">
        <input type="hidden" name="code" data-label="Häkchen-Code" data-rc-out="code">
        <label class="hp" aria-hidden="true">Bitte leer lassen<input tabindex="-1" autocomplete="off" name="_gotcha"></label>
        <label class="consent"><input type="checkbox" required><span>Ich möchte den Bericht per Mail. Meine Angaben und Häkchen werden nur dafür und für eine Rückfrage genutzt. Details im <a href="datenschutz.html">Datenschutz</a>.</span></label>
        <div><button class="btn" type="submit">Bericht anfordern <span class="arr" aria-hidden="true">→</span></button></div>
        <p class="form__note" data-form-note>Beim Absenden öffnet sich Ihr Mailprogramm mit der fertigen Nachricht an info@smblmedia.com.</p>
        <p class="form__note form__ok" role="status" hidden></p>
      </form>
    </details>
    <p class="rc__alt">Lieber gleich sehen, wie das bei Ihnen aussieht? <a class="link" href="testwoche.html">Kostenlose Testwoche →</a></p>
  </div>
</div>
<script type="application/json" id="rc-data">{js}</script>'''

FOTO = re.compile(r'<!--FOTO:([\w-]+)\|([^>|]*?)(?:\|(eager))?-->\s*(<div class="frame__ph">.*?</div>)', re.S)

def fotos(body):
    def swap(m):
        name, alt, eager = m.group(1), m.group(2).strip(), m.group(3)
        f = ROOT / 'assets' / 'fotos' / f'{name}.jpg'
        if f.exists():
            load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
            return f'<img src="assets/fotos/{name}.jpg" alt="{alt}" {load}>'
        return m.group(4)
    return FOTO.sub(swap, body)

def build():
    for frag in sorted(SRC.glob('*.html')):
        txt = frag.read_text()
        meta = dict(re.findall(r'^@(\w+):\s*(.*)$', txt.split('---', 1)[0], re.M))
        body = txt.split('---', 1)[1].strip()
        body = re.sub(r'[ \t]*<!--STD:[\w-]+-->\n?', '', body)
        body = fotos(body)
        if '<!--REFORM-CHECK-->' in body:
            body = body.replace('<!--REFORM-CHECK-->', reform_check())
        page = frag.name
        h = head(meta['title'], meta['desc'], page, meta.get('og', 'assets/og-image.jpg'), meta.get('noindex') == '1', meta.get('extra', '').replace('\\n', '\n'))
        hdr = header(meta.get('active', ''), meta.get('cta_href', 'index.html#kontakt'), meta.get('cta_text', 'Erstgespräch'), meta.get('sub', ''))
        cls = f' class="{meta["bodyclass"]}"' if meta.get('bodyclass') else ''
        cfg = '<script src="assets/config.js" defer></script>\n' if '<form' in body else ''
        html = f'{h}\n<body{cls}>\n{hdr}\n<main id="main">\n{body}\n</main>\n{FOOTER}\n{cfg}<script src="assets/site.js" defer></script>\n</body>\n</html>\n'
        if page == '404.html':
            html = re.sub(r'(href|src)="(assets/|index\.html|fahrschulen\.html|testwoche\.html|reform-check\.html|ueber-uns\.html|impressum\.html|datenschutz\.html)', r'\1="/\2', html)
        (OUT / page).write_text(html)
        print('built', page, len(html))

if __name__ == '__main__':
    build()
