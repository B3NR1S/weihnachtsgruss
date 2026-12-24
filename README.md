# 🎄 Weihnachtsgruß von Benny

Ein kleiner interaktiver Weihnachtsgruß als mobile Website – kostenlos gehostet
über GitHub Pages:

**https://b3nr1s.github.io/weihnachtsgruss/**

## Was die Seite kann

- Versiegelter Umschlag zum Öffnen (mit „B"-Siegel)
- Schneefall, Sternenhimmel, Mond und Skyline mit Münsterturm
- Weihnachtsbaum mit sechs antippbaren Kugeln – jede trägt einen Wunsch
  (Ruhe, Wärme, Gesundheit, Lachen, Zeit, Licht)
- Sind alle Kugeln an, leuchtet der Stern und die persönliche Nachricht erscheint
- Optionaler Glöckchen-Klang (WebAudio, keine Audiodatei nötig)
- Teilen-Button (Web Share API) und WhatsApp-Vorschau per Open-Graph-Tags
- Kein Tracking, keine Cookies, keine externen Abhängigkeiten

## Personalisieren

Einfach einen Namen an die URL hängen – die Seite begrüßt die Person dann
persönlich, auch auf dem Umschlag:

```
https://b3nr1s.github.io/weihnachtsgruss/?name=Anna
```

Auf der Seite gibt es unten außerdem einen kleinen Bereich
„Für jemanden personalisieren", der den Link erzeugt, kopiert oder direkt
per WhatsApp verschickt.

## Technik

- `index.html` – die komplette Seite (HTML/CSS/JS in einer Datei)
- `tools/generate_preview.py` – erzeugt `preview.png` (1200×630) für die
  WhatsApp-/Social-Vorschau
- `.github/workflows/pages.yml` – baut die Seite bei jedem Push auf `main`
  und deployt sie auf GitHub Pages

Texte und Wünsche stehen direkt in `index.html` (Abschnitt `wishes` im Script
und die Karte mit der ID `finale`) und lassen sich dort leicht ändern.
