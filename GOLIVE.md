# GOLIVE smblmedia.com · Relaunch 2027

Stand 10.12.2026 · Branch `redesign/2027-dachmarke` · nicht gepusht.

> Achtung: Das Repo ist öffentlich. Diese Datei landet mit dem Push auf GitHub (die Website liefert sie dank `_config.yml` nicht aus). Interne Punkte wie Rechtsfragen und Kundenthemen stehen deshalb nicht hier, sondern privat in Jan-HQ: `inbox/2026-12-10-website-golive.md`.

**Bottom Line:** Technisch fertig. Live ist ein Befehl (unten). Ohne Formspree-Konto funktionieren die Formulare trotzdem (öffnen wie bisher das Mailprogramm).

## Live gehen (der eine Befehl)

```bash
cd ~/Apps/website-2027 && git checkout redesign/2027-dachmarke && git fetch origin && git merge-base --is-ancestor origin/main HEAD && git push origin HEAD:main
```

- Der Teil mit `merge-base` bricht ab, falls `main` auf GitHub inzwischen neue Commits hat. Dann nichts erzwingen, Claude fragen.
- Nach 1 bis 2 Minuten live. Prüfen: https://www.smblmedia.com/fahrschulen.html (Reform-Check abhaken, ein Formular testen) und https://www.smblmedia.com/GOLIVE.md (muss „404“ zeigen).
- `CNAME` (www.smblmedia.com) liegt auf dem Branch. Geprüft am 10.12.: `origin/main` = `c96a97a`, der Branch baut direkt darauf auf (Fast-Forward, nichts geht verloren).
- Zurück auf den alten Stand, falls nötig: `git push --force-with-lease origin c96a97a:main` (nur nach Rücksprache, überschreibt `main`).

## Checkliste

### Erledigt
- [x] Akzent Rot, Fahrschul-Seiten in Sie-Form, Start bleibt du, Gebietsschutz drin, Garantie weg (als Standard markiert, Liste unten)
- [x] Formulare: Formspree-Anbindung mit Platzhalter in `assets/config.js`, Rückfall auf mailto, Honeypot `_gotcha`, Statusmeldung für Screenreader
- [x] Reform-Check als Lead-Magnet auf `/fahrschulen.html#reform-check` und `/reform-check.html`: 20 Haken, Score und drei Hebel sofort im Browser, optional Bericht als PDF über das Formular. Die Punkte kommen aus dem Generator `~/SMBL_Video/akquise/reform-check/` (Sync: `node _build/sync-reform-check.mjs`). Bericht nur auf Anfrage, kein Newsletter, keine Kaltakquise
- [x] Generator: Knopf „Code einfügen“ übernimmt den Häkchen-Code aus der Website-Anfrage
- [x] Meta, OG (mit Bildmaßen und Alt-Text), Canonical, `sitemap.xml` (lastmod 10.12.), `robots.txt`
- [x] Strukturierte Daten: LocalBusiness/ProfessionalService auf der Startseite, Service auf `/fahrschulen`
- [x] Schriften lokal, kein CDN. Inter auf lateinische Zeichen zugeschnitten (352 → 70 KB)
- [x] Calendly lädt erst nach Klick (geprüft: beim Seitenaufruf keine Anfrage an calendly.com und auch sonst keine externe Anfrage)
- [x] Datenschutz-Entwurf: Formspree, Reform-Check, Calendly mit Einwilligung per Klick, „keine Cookies, kein Tracking“, Sie-Form
- [x] Impressum geprüft: § 5 DDG, § 18 MStV, § 19 UStG. Keine Änderung nötig
- [x] Bilder: keine unverpixelten Personen. Einziges Foto `raatz.jpg` (Person von hinten), Kopf zusätzlich weichgezeichnet
- [x] Platzhalter „Foto Jan im Fahrschulauto“ auf Start, Testwoche und Über SMBL (tauscht sich automatisch, siehe Offen)
- [x] Vorschau getestet: 375 px und 1280 px, kein seitliches Scrollen auf allen 8 Seiten, Formular-Versand mit simuliertem Formspree geprüft
- [x] Lighthouse mobil (lokal ohne gzip, also eher strenger als live):

| Seite | Performance | Barrierefreiheit | Best Practices | SEO |
|---|---|---|---|---|
| Start | 99 | 100 | 100 | 100 |
| Fahrschulen | 99 | 100 | 100 | 100 |
| Testwoche | 99 | 100 | 100 | 100 |
| Reform-Check | 99 | 100 | 100 | 100 |
| Über SMBL | 100 | 100 | 100 | 100 |
| Datenschutz | 100 | 100 | 100 | 100 |

### Offen (nichts davon blockiert den Push)
1. **Formspree-Konto** (Jan, ca. 10 min, Anleitung unten). Bis dahin mailto.
2. **Datenschutz juristisch prüfen lassen** (`_build/pages/datenschutz.html`). Entwurf, keine Rechtsberatung. Fragen dazu stehen in Jan-HQ.
3. **Foto Jan im Fahrschulauto**: als `assets/fotos/jan-fahrschulauto.jpg` ablegen (Hochformat 4:5, mind. 1000 px breit, unter 300 KB), dann `python3 _build/build.py`, committen, pushen. Der Build ersetzt die drei Platzhalter automatisch.
4. **Nach dem Push**: Sitemap in der Google Search Console einreichen (`https://www.smblmedia.com/sitemap.xml`), Link-Vorschau in WhatsApp testen, Calendly-Termin „30 Minute Meeting“ in „Erstgespräch (30 Min)“ umbenennen und auf Deutsch stellen (in Calendly selbst).

## Standard-Entscheidungen zum Umdrehen

Gebaut nach den Empfehlungen vom 09.12. Die Stellen sind im Quelltext mit `<!--STD:name-->` markiert (der Build entfernt die Markierung). Zum Umdrehen reicht ein Satz an Claude, z. B. „Dreh STD:garantie um“.

| # | Entscheidung (Standard) | Wo | Umdrehen |
|---|---|---|---|
| 1 | Akzent Rot `#E3322B` | `assets/site.css:15` | „Akzent Gelb“: Zeile auf `--accent:#FFC400; --accent-ink:#111110`. Vorher ansehen: `?accent=gelb` an jede URL hängen. Die zwei OG-Bilder sind rot und müssten neu |
| 2 | Fahrschul-Seiten in Sie-Form (`STD:sie-fahrschule`) | `_build/pages/fahrschulen.html:10`, `testwoche.html:10`, `reform-check.html:9`, Check-Texte in `_build/build.py` (Funktion `reform_check`, ab Zeile 112), Datenschutz ganz | „Fahrschul-Seiten auf du“: kein Einzeiler, Claude schreibt die drei Seiten um (ca. 20 min) |
| 3 | Startseite und Über SMBL bleiben du (`STD:du-start`) | `_build/pages/index.html:6`, `ueber-uns.html:5` | „Start auch Sie“: Claude schreibt zwei Seiten um |
| 4 | Gebietsschutz „Eine Fahrschule pro Ort“ (`STD:gebietsschutz`) | `fahrschulen.html:21` (Hero), `:172` (Zusage 2), `:240` (FAQ), `testwoche.html:61` (Zahlen) | „Gebietsschutz raus“: die vier markierten Blöcke löschen |
| 5 | Keine Garantie bis zum ersten Case (`STD:garantie`) | `fahrschulen.html:169` (hier käme sie hin) | „Garantie rein“: Zusage 3 mit dem Garantie-Text aus Jan-HQ |
| 6 | Platzhalter statt Foto Jan (`STD:foto-jan`) | `index.html:188`, `testwoche.html:105`, `ueber-uns.html:18` | Foto ablegen (Offen, Punkt 3) |
| 7 | Schema-Adresse = Impressum-Adresse (`STD:schema-adresse`) | `index.html:4` (JSON-LD), Markierung `:7` | „Adresse aus dem Schema“: Block `address` in Zeile 4 löschen |
| 8 | Datenschutz ist Entwurf (`STD:datenschutz-entwurf`) | `_build/pages/datenschutz.html:5` | Nach der Prüfung Markierung löschen |
| 9 | Formular-Dienst Formspree | `assets/config.js:8` | Anderer Dienst: Endpoint-URL tauschen (der Code schickt Formulardaten mit `Accept: application/json`, das können die meisten Dienste), Datenschutz Punkt 7 anpassen |
| 10 | Reform-Check speichert nichts, den PDF-Bericht erstellt Jan von Hand in 2 Werktagen | `_build/build.py:147` (Text) | „Automatisch“ hieße PDF im Browser erzeugen. Bewusst von Hand: Jan gleicht die Haken mit den öffentlichen Profilen ab, dadurch wird der Bericht genauer |
| 11 | Raatz-Poster weichgezeichnet | `assets/posters/raatz.jpg` | Original zurück (Bedingung steht in Jan-HQ): `git show 66e2d07:assets/posters/raatz.jpg > assets/posters/raatz.jpg` |
| 12 | Öffentlich: „Die ersten drei Fahrschulen bekommen den Startpreis, längstens bis 31.03.2027“ (ohne Betrag) | `fahrschulen.html:158`, `testwoche.html:80` | „Startpreis-Satz raus“: die zwei Listenpunkte löschen |

## Formspree einrichten (3 Schritte)

1. https://formspree.io → Konto mit `info@smblmedia.com` anlegen → „New Form“, Name `smblmedia.com`. In den Form-Settings reCAPTCHA ausschalten (sonst blockt Formspree die Übermittlung per Skript, im Dashboard prüfen) und die Domain auf `www.smblmedia.com` beschränken.
2. Die Form-URL (`https://formspree.io/f/xxxxxxxx`) in `assets/config.js` Zeile 8 statt `https://formspree.io/f/DEINE-FORM-ID` eintragen.
3. Commit + Push (Befehl oben), dann eine Testanfrage über `/testwoche.html` schicken und im Postfach prüfen. Ab dann steht unter den Formularen automatisch „Ihre Angaben gehen über unseren Formular-Dienst Formspree …“.

Kostenlos: 50 Einsendungen pro Monat, Formulare unbegrenzt, Einsendungen 30 Tage im Dashboard (formspree.io/plans, gelesen 10.12.2026).

## Reform-Check: Ablauf bei einer PDF-Anfrage
1. Mail „Reform-Check 2027: Bericht als PDF · Name“ kommt an (Score, Bereiche, Häkchen-Code, Fahrschule, Ort).
2. Generator `~/SMBL_Video/akquise/reform-check/index.html` öffnen → „Code einfügen“ → Code rein, Fahrschule und Ort eintragen, Häkchen an Google, Instagram und Website gegenprüfen, drei Reel-Ideen wählen, „PDF / Drucken“.
3. Antwort mit PDF, Jan sendet selbst. Nur diese eine Mail, keine Serie ohne Antwort. Lead im CRM eintragen.

## Bauen und Vorschau
- Seiten ändern: `_build/pages/*.html`, dann `python3 _build/build.py`. Check-Punkte ändern: im Generator, dann `node _build/sync-reform-check.mjs && python3 _build/build.py`.
- Lokal ansehen: `python3 -m http.server 8773` im Repo, dann http://127.0.0.1:8773/fahrschulen.html
- Private Vorschau: https://claude.ai/artifact/Ga1Rwm9Yzqd4ahE9angJXZ
