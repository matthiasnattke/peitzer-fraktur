# Peitzer Fraktur

![Peitzer Fraktur](specimens/01-titelbild.webp)

Eine freie Frakturschrift in sieben Schnitten. Neun Buchstaben, **c, e, G, h, i, n, s, t und u**, sind nach einem gerasterten Schriftzug neu gezeichnet. Alle anderen Zeichen stammen aus [UnifrakturMaguntia](https://fonts.google.com/specimen/UnifrakturMaguntia) und wurden in der Strichstärke angeglichen.

**Download:** [PeitzerFraktur-2.1.zip](https://github.com/matthiasnattke/peitzer-fraktur/releases/download/v2.1/PeitzerFraktur-2.1.zip) (alle Schnitte als TTF und WOFF2, mit Lizenz)

Wie die Schrift an einem Abend entstanden ist, steht im [Blogbeitrag auf couch-blog.de](https://couch-blog.de/2026/12/16/peitzer-fraktur-schriftfamilie/) (ab 16. Dezember 2026), im [Bericht](docs/Peitzer-Fraktur-Bericht.pdf) und in der [Präsentation](docs/Peitzer-Fraktur-Praesentation.pdf).

*English summary: Peitzer Fraktur is a free blackletter family in seven styles, derived from UnifrakturMaguntia under the SIL Open Font License 1.1. Nine letters (c, e, G, h, i, n, s, t and u) were redrawn from a rasterised piece of lettering; the other weights and styles are computed from the regular outlines. Everything needed to rebuild the fonts is in this repository.*

## Die Schnitte

![Die sieben Schnitte](specimens/02-familie.webp)

| Schnitt | Im Schriftmenü | Entstehung |
|---|---|---|
| Regular | Peitzer Fraktur | neun Buchstaben nachgezeichnet, übrige Zeichen 6 Einheiten je Seite verstärkt |
| Bold | Peitzer Fraktur, Fett | Umriss 20 Einheiten je Seite nach außen |
| Italic | Peitzer Fraktur, Kursiv | um 10 Grad schräggestellt |
| Bold Italic | Peitzer Fraktur, Fett und Kursiv | Bold, schräggestellt |
| Light | Peitzer Fraktur Light | Umriss 20 Einheiten je Seite nach innen |
| Kontur | Peitzer Fraktur Kontur | Ring um den Umriss, 12 Einheiten außen und 26 innen |
| Versal | Peitzer Fraktur Versal | Kleinbuchstaben zeigen auf die Großbuchstaben |

Jeder Schnitt hat 270 Zeichen. Eine Einheit ist 1/2048 der Schriftgröße.

## Installieren

1. ZIP herunterladen und entpacken.
2. Die Dateien aus `ttf` installieren: unter macOS per Doppelklick in der Schriftsammlung, unter Windows per Rechtsklick und „Installieren“.
3. Programme, die schon geöffnet sind, beenden und neu starten. PowerPoint liest die Schriftliste nur beim Start.

## Zweifarbig setzen

![Gold dahinter, Kontur darüber](specimens/06-zweifarbig.webp)

Kontur und Regular haben dieselben Buchstabenbreiten. Zwei gleiche Textfelder übereinander ergeben eine zweifarbige Schrift: Regular in der Füllfarbe hinten, Kontur in der Randfarbe darüber. In einer Lage geht es mit Regular, Füllfarbe und der Textkontur des Programms.

In PowerPoint sitzt die Schrift tiefer, als die Maße der Datei erwarten lassen. Wer eine Zeile genau platzieren muss, verankert das Textfeld an der Unterkante.

## Auf Webseiten

```css
@font-face {
  font-family: "Peitzer Fraktur";
  src: url("PeitzerFraktur-Regular.woff2") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}
@font-face {
  font-family: "Peitzer Fraktur";
  src: url("PeitzerFraktur-Bold.woff2") format("woff2");
  font-weight: 700;
  font-style: normal;
  font-display: swap;
}
h1 { font-family: "Peitzer Fraktur", serif; }
```

Die WOFF2-Dateien liegen in `fonts/webfonts`, zwischen 37 und 64 KB je Schnitt.

## Beispiele

![Anwendungsbeispiele](specimens/07-beispiele.webp)

## Selbst bauen

Die Schrift lässt sich vollständig aus diesem Repository neu erzeugen. Die private Vorlage, aus der der Schriftzug stammt, wird dafür nicht gebraucht: Ausgangspunkt ist die Maske der neun Buchstaben in `sources/buchstaben-maske.png`. Darin stehen sie in alphabetischer Folge.

```sh
pip install -r requirements.txt
python3 scripts/02_buchstaben_nachzeichnen.py sources/buchstaben-maske.png \
        sources/basisschrift/UnifrakturMaguntia-Book.ttf build/zwischenschrift.ttf
python3 scripts/03_familie_bauen.py build/zwischenschrift.ttf build/ttf
python3 scripts/04_webfonts.py build/ttf build/webfonts
```

| Skript | Aufgabe |
|---|---|
| `01_maske_aus_bild.py` | macht aus einem zweifarbigen Schriftzug im Bild eine Schwarz-Weiß-Maske (zur Dokumentation und für eigene Schriftzüge) |
| `02_buchstaben_nachzeichnen.py` | zeichnet die Buchstaben der Maske mit potrace nach, baut sie in die Grundschrift ein, entfernt betroffene Ligaturen, setzt das ü neu zusammen |
| `03_familie_bauen.py` | berechnet die sieben Schnitte mit skia-pathops und setzt Namen und Stilverknüpfung |
| `04_webfonts.py` | speichert die TTF-Dateien als WOFF2 |
| `grafiken/` | erzeugt die Grafiken, die Präsentation und den Bericht mit HTML und Chrome |

![Der Weg](specimens/03-weg.webp)

## Grenzen

- Nur neun Buchstaben gehen auf den Schriftzug zurück. Alle anderen Formen sind UnifrakturMaguntia.
- Die Vorlage war nur rund 100 Pixel hoch. Die Konturen der neun Buchstaben sind deshalb etwas grob.
- Light und Bold sind berechnet, nicht gezeichnet. Italic ist eine schräggestellte Regular.
- Ligaturen mit den neun Buchstaben fehlen, auch ch, ck und tz.
- ë, ì, í, î, ï und š haben noch die Grundform aus UnifrakturMaguntia.
- Die Herkunft des Schriftzugs ist unbekannt. Unter elf freien Frakturschriften und den 75 Frakturfamilien bei Adobe Fonts fand sich keine Übereinstimmung.
- Gesehen wurde die Schrift in PowerPoint für Mac und in der Schriftsammlung von macOS. Windows und andere Programme sind nicht getestet.

## Lizenz und Dank

Die Schrift, die Skripte und die Unterlagen stehen unter der [SIL Open Font License 1.1](OFL.txt). Die Schrift darf frei genutzt, eingebettet, verändert und weitergegeben werden, auch gewerblich. Einzeln verkauft werden darf sie nicht, und Abwandlungen müssen unter derselben Lizenz bleiben. Der Name UnifrakturMaguntia ist reserviert, deshalb heißt die Abwandlung anders.

- UnifrakturMaguntia: j. „mach“ wust, © 2010
- Mainzer Fraktur, die Grundlage von UnifrakturMaguntia: Peter Wiegel, © 2009
- Peitzer Fraktur: Matthias Nattke und Uwe Ackermann, gebaut zusammen mit Claude (Anthropic), Dezember 2026

Änderungen stehen im [FONTLOG](FONTLOG.txt).
