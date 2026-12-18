# Peitzer Fraktur

[Deutsch](README.md) · **English**

![Peitzer Fraktur](specimens/en/01-titelbild.webp)

A free Fraktur (blackletter) typeface in eight styles. Nine letters, **c, e, G, h, i, n, s, t and u**, were redrawn from a rasterised piece of lettering. All other glyphs come from [UnifrakturMaguntia](https://fonts.google.com/specimen/UnifrakturMaguntia) and were adjusted in stroke weight.

**Download:** [PeitzerFraktur-2.2.zip](https://github.com/matthiasnattke/peitzer-fraktur/releases/download/v2.2/PeitzerFraktur-2.2.zip) (seven styles as TTF and WOFF2, 0.7 MB). The eighth style, Text, is new in version 2.3 and not yet in the package. All files are available individually in [`fonts/ttf`](fonts/ttf) and [`fonts/webfonts`](fonts/webfonts).

How the typeface was made is told in the [blog post on couch-blog.de](https://couch-blog.de/peitzer-fraktur), in the [report](docs/Peitzer-Fraktur-Report.pdf) and in the [slides](docs/Peitzer-Fraktur-Slides.pdf).

The style names Kontur (outline) and Versal (capitals), the file names and the font menu names are German and stay as they are.

## New in version 2.3: the reading style Text

![The Text style next to Regular](specimens/en/11-text.webp)

The **Text** style is meant for small sizes on screen: standfirsts, quotations, captions. It is not made for whole pages of running text either.

- **Lighter and wider:** stems are 22 units per side thinner, hairlines keep their weight, and every glyph has 22 units of extra spacing.
- **Simplified letters:** the capitals A to Z and the lowercase k, x, y and z are redrawn with a simulated broad-nib pen, with broken instead of round curves. Readers who are not used to Fraktur can read them at once.
- **Kerning:** 580 letter pairs, measured from the outlines.

The seven other styles are unchanged from version 2.2.

## Version 2.2: three local features

![Lower Sorbian letters, ligatures and ornaments](specimens/en/10-lokal.webp)

- **Lower Sorbian letters:** č, ć, ě, ł, ń, ŕ, ś and ź, lowercase and capital. Together with š, ž and ó, which already existed, names such as Picnjo, Chóśebuz or Błota can now be set. Lower Sorbian is the Slavic language of the region around Peitz (Picnjo) and Cottbus (Chóśebuz).
- **Ligatures ch, ck and tz:** composed from the new letter shapes. Applications that support ligatures insert them automatically while typing.
- **Two ornaments:** a carp at U+E000 and the Peitz fortress tower at U+E001, both drawn in simplified form. The characters are in Unicode’s Private Use Area and can be copied from here: `` (carp), `` (tower). Without the font they appear as empty boxes.

## The styles

![Seven of the eight styles](specimens/en/02-familie.webp)

| Style | In the font menu | How it is made |
|---|---|---|
| Regular | Peitzer Fraktur | nine letters traced, remaining glyphs emboldened by 6 units per side |
| Bold | Peitzer Fraktur, Bold | outline moved 20 units per side outwards |
| Italic | Peitzer Fraktur, Italic | slanted by 10 degrees |
| Bold Italic | Peitzer Fraktur, Bold and Italic | Bold, slanted |
| Light | Peitzer Fraktur Light | outline moved 20 units per side inwards |
| Kontur | Peitzer Fraktur Kontur | ring around the outline, 12 units outside and 26 inside |
| Versal | Peitzer Fraktur Versal | lowercase letters point to the capitals |
| Text | Peitzer Fraktur Text | stems 22 units per side thinner, capitals and k, x, y, z redrawn |

Every style has 288 glyphs. One unit is 1/2048 of the font size.

## Installing

1. Download and unpack the ZIP.
2. Install the files from `ttf`: on macOS by double-clicking them in Font Book, on Windows by right-clicking and choosing “Install”.
3. Quit and restart applications that are already open. PowerPoint reads the font list only at start-up.

## Two-colour setting

![Gold behind, Kontur on top](specimens/en/06-zweifarbig.webp)

Kontur and Regular have the same letter widths. Two identical text boxes on top of each other give a two-colour type: Regular in the fill colour behind, Kontur in the edge colour on top. In a single layer it works with Regular, a fill colour and the text outline of the application.

In PowerPoint the type sits lower than the metrics of the file suggest. If you need to place a line exactly, anchor the text box at its bottom edge.

## On web pages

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

The WOFF2 files are in `fonts/webfonts`, between 38 and 65 KB per style.

## Examples

![Examples of use](specimens/en/07-beispiele.webp)

## Building it yourself

The typeface can be rebuilt completely from this repository. The private template the lettering came from is not needed: the starting point is the mask of the nine letters in `sources/buchstaben-maske.png`, where they stand in alphabetical order.

```sh
pip install -r requirements.txt
python3 scripts/02_buchstaben_nachzeichnen.py sources/buchstaben-maske.png \
        sources/basisschrift/UnifrakturMaguntia-Book.ttf build/zwischenschrift.ttf
python3 scripts/03_familie_bauen.py build/zwischenschrift.ttf build/ttf
python3 scripts/05_textschnitt.py build/ttf/PeitzerFraktur-Regular.ttf build/ttf
python3 scripts/04_webfonts.py build/ttf build/webfonts
```

| Script | Task |
|---|---|
| `01_maske_aus_bild.py` | turns two-coloured lettering in an image into a black-and-white mask (for documentation and for your own lettering) |
| `02_buchstaben_nachzeichnen.py` | traces the letters of the mask with potrace, puts them into the base font, removes the ligatures affected and rebuilds the ü |
| `03_familie_bauen.py` | computes the seven styles with skia-pathops and sets names and style linking |
| `05_textschnitt.py` | builds the Text style from Regular: contrast, spacing, broad-nib letters, accents, kerning |
| `04_webfonts.py` | saves the TTF files as WOFF2 |
| `grafiken/` | produces the graphics, the slides and the report with HTML and Chrome, in German and in English (`--en` or `en`) |

The scripts and file names are German; each script has an English description at the top. A small glossary: *Maske* mask, *Buchstaben nachzeichnen* trace letters, *Familie bauen* build family, *Basisschrift* base font, *Zwischenschrift* intermediate font, *Grafiken* graphics, *Unterlagen* documents.

![The process](specimens/en/03-weg.webp)

## Limitations

- Only nine letters go back to the lettering. All other shapes are UnifrakturMaguntia.
- The template was only about 100 pixels high. The contours of the nine letters are therefore somewhat coarse.
- Light and Bold are computed, not drawn. Italic is a slanted Regular.
- The ligatures ch, ck and tz are pushed together from single shapes, not drawn specially. Other ligatures with the nine letters are missing.
- The Lower Sorbian letters are composed of base shape and accent; no native speaker has checked them. The stroke of the Ł came out rather short.
- In the Text style the capitals are closer to a broken roman than to Fraktur; as a piece of lettering it is weaker than Regular. Its letters are computed from stroke paths, not balanced by hand. ck and tz stand side by side there instead of forming ligatures. It was checked only in a browser (Chromium), not in Word or PowerPoint.
- In the Italic style the ornaments are slanted too. The Versal style has no ligatures.
- ë, ì, í, î, ï and š still have the base shape from UnifrakturMaguntia.
- The origin of the lettering is unknown. No match was found among eleven free Fraktur typefaces and the 75 Fraktur families at Adobe Fonts.
- The typeface has been seen in PowerPoint for Mac and in Font Book on macOS. Windows and other applications have not been tested.

## Licence and credits

The typeface, the scripts and the documents are released under the [SIL Open Font License 1.1](OFL.txt). The typeface may be used, embedded, modified and redistributed freely, also commercially. It may not be sold on its own, and derivatives must remain under the same licence. The name UnifrakturMaguntia is reserved, which is why the derivative has a different name.

- UnifrakturMaguntia: j. “mach” wust, © 2010
- Mainzer Fraktur, the basis of UnifrakturMaguntia: Peter Wiegel, © 2009
- Peitzer Fraktur: Matthias Nattke and Uwe Ackermann, built together with Claude (Anthropic), December 2026

Changes are listed in the [FONTLOG](FONTLOG.txt), in German and English.
