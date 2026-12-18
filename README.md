# Peitzer Fraktur

**Deutsch** · [English](README.en.md)

![Peitzer Fraktur](specimens/01-titelbild.webp)

Eine freie Frakturschrift in acht Schnitten. Neun Buchstaben, **c, e, G, h, i, n, s, t und u**, sind nach einem gerasterten Schriftzug neu gezeichnet. Alle anderen Zeichen stammen aus [UnifrakturMaguntia](https://fonts.google.com/specimen/UnifrakturMaguntia) und wurden in der Strichstärke angeglichen.

**Download:** [PeitzerFraktur-2.2.zip](https://github.com/matthiasnattke/peitzer-fraktur/releases/download/v2.2/PeitzerFraktur-2.2.zip) (sieben Schnitte als TTF und WOFF2, 0,7 MB). Der achte Schnitt, Text, ist neu in Version 2.3 und noch nicht im Paket. Alle Dateien liegen einzeln in [`fonts/ttf`](fonts/ttf) und [`fonts/webfonts`](fonts/webfonts).

Wie die Schrift entstanden ist, steht im [Blogbeitrag auf couch-blog.de](https://couch-blog.de/peitzer-fraktur), im [Bericht](docs/Peitzer-Fraktur-Bericht.pdf) und in der [Präsentation](docs/Peitzer-Fraktur-Praesentation.pdf).

## Neu in Version 2.3: der Lese-Schnitt Text

![Der Schnitt Text neben dem Schnitt Regular](specimens/11-text.webp)

Der Schnitt **Text** ist für kleine Größen am Bildschirm gedacht: Vorspann, Zitate, Bildunterschriften. Für ganze Seiten Fließtext ist auch er nicht gemacht.

- **Leichter und weiter:** Die Stämme sind um 22 Einheiten je Seite schmaler, die Haarstriche behalten ihre Stärke, jedes Zeichen hat 22 Einheiten mehr Abstand.
- **Vereinfachte Buchstaben:** Die Großbuchstaben A bis Z und die Kleinbuchstaben k, x, y und z sind mit einer simulierten Breitfeder neu gezeichnet, mit geknickten statt runden Bögen. Wer keine Fraktur gewohnt ist, liest sie auf Anhieb.
- **Unterschneidung:** 580 Buchstabenpaare, aus den Umrissen gemessen.

Die sieben anderen Schnitte sind gegenüber Version 2.2 unverändert.

## Version 2.2: drei Peitzer Eigenheiten

![Niedersorbische Buchstaben, Ligaturen und Zierstücke](specimens/10-lokal.webp)

- **Niedersorbische Buchstaben:** č, ć, ě, ł, ń, ŕ, ś und ź, klein und groß. Zusammen mit š, ž und ó, die es schon gab, lassen sich damit Namen wie Picnjo, Chóśebuz oder Błota setzen.
- **Ligaturen ch, ck und tz:** aus den neuen Buchstabenformen zusammengesetzt. Programme, die Ligaturen unterstützen, setzen sie beim Schreiben von selbst ein.
- **Zwei Zierstücke:** ein Karpfen auf U+E000 und der Peitzer Festungsturm auf U+E001, beide vereinfacht gezeichnet. Die Zeichen liegen im privaten Bereich von Unicode und lassen sich hier kopieren: `` (Karpfen), `` (Turm). Ohne die Schrift erscheinen sie als leere Kästchen.

## Die Schnitte

![Sieben der acht Schnitte](specimens/02-familie.webp)

| Schnitt | Im Schriftmenü | Entstehung |
|---|---|---|
| Regular | Peitzer Fraktur | neun Buchstaben nachgezeichnet, übrige Zeichen 6 Einheiten je Seite verstärkt |
| Bold | Peitzer Fraktur, Fett | Umriss 20 Einheiten je Seite nach außen |
| Italic | Peitzer Fraktur, Kursiv | um 10 Grad schräggestellt |
| Bold Italic | Peitzer Fraktur, Fett und Kursiv | Bold, schräggestellt |
| Light | Peitzer Fraktur Light | Umriss 20 Einheiten je Seite nach innen |
| Kontur | Peitzer Fraktur Kontur | Ring um den Umriss, 12 Einheiten außen und 26 innen |
| Versal | Peitzer Fraktur Versal | Kleinbuchstaben zeigen auf die Großbuchstaben |
| Text | Peitzer Fraktur Text | Stämme 22 Einheiten je Seite schmaler, Großbuchstaben und k, x, y, z neu gezeichnet |

Jeder Schnitt hat 288 Zeichen. Eine Einheit ist 1/2048 der Schriftgröße.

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

Die WOFF2-Dateien liegen in `fonts/webfonts`, zwischen 38 und 65 KB je Schnitt.

## Beispiele

![Anwendungsbeispiele](specimens/07-beispiele.webp)

## Selbst bauen

Die Schrift lässt sich vollständig aus diesem Repository neu erzeugen. Die private Vorlage, aus der der Schriftzug stammt, wird dafür nicht gebraucht: Ausgangspunkt ist die Maske der neun Buchstaben in `sources/buchstaben-maske.png`. Darin stehen sie in alphabetischer Folge.

```sh
pip install -r requirements.txt
python3 scripts/02_buchstaben_nachzeichnen.py sources/buchstaben-maske.png \
        sources/basisschrift/UnifrakturMaguntia-Book.ttf build/zwischenschrift.ttf
python3 scripts/03_familie_bauen.py build/zwischenschrift.ttf build/ttf
python3 scripts/05_textschnitt.py build/ttf/PeitzerFraktur-Regular.ttf build/ttf
python3 scripts/04_webfonts.py build/ttf build/webfonts
```

| Skript | Aufgabe |
|---|---|
| `01_maske_aus_bild.py` | macht aus einem zweifarbigen Schriftzug im Bild eine Schwarz-Weiß-Maske (zur Dokumentation und für eigene Schriftzüge) |
| `02_buchstaben_nachzeichnen.py` | zeichnet die Buchstaben der Maske mit potrace nach, baut sie in die Grundschrift ein, entfernt betroffene Ligaturen, setzt das ü neu zusammen |
| `03_familie_bauen.py` | berechnet die sieben Schnitte mit skia-pathops und setzt Namen und Stilverknüpfung |
| `05_textschnitt.py` | baut aus dem Schnitt Regular den Schnitt Text: Kontrast, Laufweite, Breitfeder-Buchstaben, Akzente, Unterschneidung |
| `04_webfonts.py` | speichert die TTF-Dateien als WOFF2 |
| `grafiken/` | erzeugt die Grafiken, die Präsentation und den Bericht mit HTML und Chrome, auf Deutsch und Englisch (`--en` bzw. `en`) |

![Der Weg](specimens/03-weg.webp)

## Grenzen

- Nur neun Buchstaben gehen auf den Schriftzug zurück. Alle anderen Formen sind UnifrakturMaguntia.
- Die Vorlage war nur rund 100 Pixel hoch. Die Konturen der neun Buchstaben sind deshalb etwas grob.
- Light und Bold sind berechnet, nicht gezeichnet. Italic ist eine schräggestellte Regular.
- Die Ligaturen ch, ck und tz sind aus Einzelformen zusammengeschoben, nicht eigens gezeichnet. Weitere Ligaturen mit den neun Buchstaben fehlen.
- Die niedersorbischen Buchstaben sind aus Grundform und Akzent zusammengesetzt; ein Muttersprachler hat sie nicht geprüft. Der Strich im Ł ist knapp geraten.
- Im Schnitt Text sind die Großbuchstaben eher eine gebrochene Antiqua als Fraktur; als Schriftzug wirkt er schwächer als Regular. Seine Buchstaben sind aus Linienzügen berechnet, nicht von Hand ausgeglichen. ck und tz stehen dort nebeneinander statt als Ligatur. Geprüft wurde er nur im Browser (Chromium), nicht in Word oder PowerPoint.
- Im Schnitt Italic stehen auch die Zierstücke schräg. Im Schnitt Versal gibt es keine Ligaturen.
- ë, ì, í, î, ï und š haben noch die Grundform aus UnifrakturMaguntia.
- Die Herkunft des Schriftzugs ist unbekannt. Unter elf freien Frakturschriften und den 75 Frakturfamilien bei Adobe Fonts fand sich keine Übereinstimmung.
- Gesehen wurde die Schrift in PowerPoint für Mac und in der Schriftsammlung von macOS. Windows und andere Programme sind nicht getestet.

## Lizenz und Dank

Die Schrift, die Skripte und die Unterlagen stehen unter der [SIL Open Font License 1.1](OFL.txt). Die Schrift darf frei genutzt, eingebettet, verändert und weitergegeben werden, auch gewerblich. Einzeln verkauft werden darf sie nicht, und Abwandlungen müssen unter derselben Lizenz bleiben. Der Name UnifrakturMaguntia ist reserviert, deshalb heißt die Abwandlung anders.

- UnifrakturMaguntia: j. „mach“ wust, © 2010
- Mainzer Fraktur, die Grundlage von UnifrakturMaguntia: Peter Wiegel, © 2009
- Peitzer Fraktur: Matthias Nattke und Uwe Ackermann, gebaut zusammen mit Claude (Anthropic), Dezember 2026

Änderungen stehen im [FONTLOG](FONTLOG.txt).
