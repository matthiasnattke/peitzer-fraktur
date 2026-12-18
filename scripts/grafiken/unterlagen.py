"""Präsentation (16:9) und Bericht (A4) zur Entstehung der Peitzer Fraktur als PDF.

Aufruf: python3 unterlagen.py ZIELORDNER BILDERORDNER [en]

Slides (16:9) and report (A4) on the making of Peitzer Fraktur as PDF.
Usage: python3 unterlagen.py TARGET_DIR IMAGE_DIR [en]
With "en" the English versions are written (Peitzer-Fraktur-Slides.pdf and
Peitzer-Fraktur-Report.pdf); IMAGE_DIR must then hold the English graphics.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from playwright.sync_api import sync_playwright

OUT = sys.argv[1]
MASK = (kit.ROOT / 'sources' / 'buchstaben-maske.png').as_uri()
BILDER = sys.argv[2]        # Ordner mit den JPG-Fassungen der Grafiken
REPO = 'github.com/matthiasnattke/peitzer-fraktur'
if len(sys.argv) > 3 and sys.argv[3] == 'en':
    kit.SPRACHE = 'en'
EN = kit.SPRACHE == 'en'
PDF_FOLIEN = 'Peitzer-Fraktur-Slides.pdf' if EN else 'Peitzer-Fraktur-Praesentation.pdf'
PDF_BERICHT = 'Peitzer-Fraktur-Report.pdf' if EN else 'Peitzer-Fraktur-Bericht.pdf'
TEXTBILD = 'file://' + next(os.path.abspath(os.path.join(BILDER, f)) for f in ('11-text.jpg', '11-text.png', '11-text.webp') if os.path.exists(os.path.join(BILDER, f)))      # aus textschnitt.py

# ------------------------------------------------------------------ Folien
SCSS = '''
@page{size:1600px 900px;margin:0}
.slide{width:1600px;height:900px;page-break-after:always;position:relative;overflow:hidden}
.slide>.g{position:absolute;inset:0}
.tx{position:absolute;top:84px;left:120px;right:120px;bottom:84px}
.tx h1{font-family:'Peitzer Fraktur';font-weight:400;font-size:68px;line-height:1.08;margin:4px 0 26px}
.tx p,.tx li{font-size:36px;line-height:1.36}
.tx ul{list-style:none}.tx li{padding-left:36px;position:relative;margin-bottom:22px}
.tx li::before{content:'';position:absolute;left:4px;top:20px;width:12px;height:12px;background:var(--gold2);transform:rotate(45deg)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:56px}
table{border-collapse:collapse;width:100%;font-size:29px}
th{font-family:Inter;font-weight:600;font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:var(--gold2);text-align:left;padding:8px 12px;border-bottom:2px solid var(--gold)}
td{padding:11px 12px;border-bottom:1px solid rgba(156,123,63,.35);vertical-align:top}
td.n{font-family:Inter;font-variant-numeric:tabular-nums;text-align:right}
.pg{position:absolute;right:58px;bottom:44px;font-family:Inter;font-size:14px;color:var(--gold2);letter-spacing:.1em}
.dark .pg{color:var(--gold)}
code{font-family:'DejaVu Sans Mono',monospace;font-size:.78em;background:rgba(156,123,63,.14);padding:1px 6px;border-radius:3px}
.big{font-family:Inter;font-weight:700;font-size:84px;line-height:1;color:var(--red)}
'''
def text_slide(label, title, body, dark=False):
    return f'<div class="g{" dark" if dark else ""}" style="width:1600px;height:900px"><div class="frame"></div><div class="tx"><div class="lab">{label}</div><h1>{title}</h1>{body}</div></div>'

def slides():
    S = []
    S.append(kit.g_titel())
    S.append(text_slide('Ausgangslage', 'Ein Schriftzug ohne Schrift', f'''<div class="two"><div><ul>
<li>In einer privaten Vorlage stand ein Wort in Fraktur. Es lag nur als Bild vor, rund 100 Pixel hoch.</li>
<li>Gesucht war eine Schrift, mit der sich dieses Wort und andere Wörter neu setzen lassen.</li>
<li>Die Vorlage selbst bleibt privat. Gezeigt werden hier nur die Buchstabenformen, die daraus entstanden sind.</li>
<li>Alles Folgende geschah am 15. Dezember 2026.</li></ul></div>
<div style="text-align:center"><img src="{kit.pixel_g(30)}" style="height:470px;image-rendering:pixelated"><div class="cap" style="margin-top:12px">So grob war die Vorlage ungefähr (nachgestellt aus der fertigen Schrift)</div></div></div>'''))
    S.append(text_slide('Die Suche', 'Keine Schrift passte genau', '''<div class="two"><div><ul>
<li>Elf freie Frakturschriften wurden mit dem Schriftzug verglichen.</li>
<li>Bei Adobe Fonts stehen 75 Familien unter „Fraktur“. Eine klassische Fraktur wie im Schriftzug war nicht darunter.</li>
<li>Am nächsten kam <b>UnifrakturMaguntia</b>: gleicher Typ, andere Details.</li>
<li>Vermutlich wurde der Schriftzug nie aus einer Schriftdatei gesetzt.</li></ul></div>
<div><table><tr><th>Verglichen</th><th>Ergebnis</th></tr>
<tr><td>UnifrakturMaguntia</td><td>nächster Treffer, wird Grundlage</td></tr><tr><td>UnifrakturCook</td><td>zu fett, andere Formen</td></tr>
<tr><td>Pirata One, New Rocker, Grenze Gotisch</td><td>keine Fraktur im engeren Sinn</td></tr><tr><td>Jacquard, Texturina, Manufacturing Consent</td><td>Textura oder Zierschrift</td></tr>
<tr><td>Adobe: Blonde Fraktur, Eskapade Fraktur</td><td>modern oder kalligrafisch</td></tr></table></div></div>'''))
    S.append(kit.g_weg())
    S.append(text_slide('Schritt 1 und 2', 'Aus zwei Farben wird eine Fläche', f'''<p style="max-width:1300px">Der Schriftzug hatte eine dunkle Kontur und eine goldene Innenfläche. Eine Schrift braucht eine geschlossene Form. Die Kontur entsteht per Schwellwert. Jede Fläche, die sie einschließt, wird gefüllt, wenn sie dunkler ist als das Papier. Echte Öffnungen wie im e bleiben frei.</p>
<div style="margin:30px 0 18px;background:#fff;border:1px solid rgba(156,123,63,.45);padding:18px 26px;text-align:center"><img src="{MASK}" style="height:330px"></div>
<div class="cap">Die Maske der neun Buchstaben, alphabetisch geordnet und sechsfach vergrößert berechnet. Aus ihr lässt sich die Schrift vollständig neu bauen.</div>'''))
    S.append(text_slide('Schritt 3', 'Von Pixeln zu Kurven', '''<div class="two"><div><ul>
<li><b>potrace</b> legt Kurven um jede Form der Maske.</li>
<li>Maßstab: Das n soll so hoch sein wie das n der Grundschrift. Das ergibt 3,10 Schrifteinheiten je Pixel der Maske.</li>
<li>Die Kurven werden für TrueType in quadratische Kurven umgerechnet.</li>
<li>Jeder Buchstabe bekommt links und rechts 45 Einheiten Abstand.</li></ul></div>
<div><table><tr><th>Buchstabe</th><th style="text-align:right">Punkte</th><th style="text-align:right">Breite neu</th><th style="text-align:right">Breite vorher</th></tr>
<tr><td class="fr" style="font-size:34px">c</td><td class="n">77</td><td class="n">667</td><td class="n">726</td></tr><tr><td class="fr" style="font-size:34px">e</td><td class="n">93</td><td class="n">655</td><td class="n">741</td></tr>
<tr><td class="fr" style="font-size:34px">G</td><td class="n">333</td><td class="n">1552</td><td class="n">1577</td></tr><tr><td class="fr" style="font-size:34px">h</td><td class="n">152</td><td class="n">841</td><td class="n">908</td></tr>
<tr><td class="fr" style="font-size:34px">i</td><td class="n">83</td><td class="n">587</td><td class="n">559</td></tr><tr><td class="fr" style="font-size:34px">n</td><td class="n">134</td><td class="n">1058</td><td class="n">1032</td></tr>
<tr><td class="fr" style="font-size:34px">s</td><td class="n">129</td><td class="n">891</td><td class="n">855</td></tr><tr><td class="fr" style="font-size:34px">t</td><td class="n">106</td><td class="n">642</td><td class="n">633</td></tr>
<tr><td class="fr" style="font-size:34px">u</td><td class="n">149</td><td class="n">1077</td><td class="n">1032</td></tr></table></div></div>'''))
    S.append(kit.g_vergleich())
    S.append(text_slide('Schritt 4', 'Einbau in die Grundschrift', '''<div class="two"><div><ul style="font-size:0"><style>.s8 li{font-size:32px;margin-bottom:16px}</style></ul><ul class="s8">
<li>Die neun Buchstaben ersetzen ihre Vorgänger in UnifrakturMaguntia. Alle anderen der 270 Zeichen bleiben.</li>
<li><b>Ligaturen:</b> 38 von 65 Regeln enthielten einen der neun Buchstaben, etwa ch, ck, tz und fi. Sie wurden entfernt, sonst wäre dort die alte Form erschienen.</li>
<li><b>Umlaut:</b> Das ü ist aus dem neuen u und den alten Punkten neu zusammengesetzt.</li>
<li><b>Name:</b> Die Lizenz reserviert den Namen UnifrakturMaguntia. Die Abwandlung heißt deshalb Peitzer Fraktur.</li></ul></div>
<div style="text-align:center;padding-top:20px;font-feature-settings:'liga' 0,'rlig' 0"><div class="fr" style="font-size:150px;line-height:1.1"><span style="color:var(--red)">ch</span> <span style="color:var(--red)">tz</span> <span style="color:var(--red)">ü</span></div>
<div class="cap" style="margin-top:10px">Stand 2.1: Einzelbuchstaben statt Ligaturen, neues ü</div>
<div class="fr" style="font-size:110px;line-height:1.2;margin-top:44px">Schützenfest</div><div class="cap">Mischsatz aus neuen und übernommenen Zeichen</div></div></div>'''))
    S.append(kit.g_zeichensatz())
    S.append(kit.g_gewichte())
    S.append(text_slide('Schritt 5', 'Sieben Schnitte, sechs davon berechnet', '''<table style="font-size:27px"><tr><th>Schnitt</th><th>Wie er entsteht</th><th>Im Schriftmenü</th></tr>
<tr><td class="fr" style="font-size:38px">Regular</td><td>übernommene Zeichen 6 Einheiten je Seite kräftiger, passend zu den neuen</td><td>Peitzer Fraktur</td></tr>
<tr><td class="frb" style="font-size:38px">Bold</td><td>Umriss 20 Einheiten je Seite nach außen</td><td>Peitzer Fraktur, Fett</td></tr>
<tr><td class="fri" style="font-size:38px">Italic</td><td>um 10 Grad schräggestellt, Fraktur kennt keine echte Kursive</td><td>Peitzer Fraktur, Kursiv</td></tr>
<tr><td class="frbi" style="font-size:38px;white-space:nowrap">Bold Italic</td><td>Bold, schräggestellt</td><td>Peitzer Fraktur, Fett und Kursiv</td></tr>
<tr><td class="frl" style="font-size:38px">Light</td><td>Umriss 20 Einheiten nach innen, bei 9 Zeichen weniger</td><td>Peitzer Fraktur Light</td></tr>
<tr><td class="frk" style="font-size:38px">Kontur</td><td>Ring um den Umriss: 12 Einheiten außen, 26 innen</td><td>Peitzer Fraktur Kontur</td></tr>
<tr><td class="frv" style="font-size:38px">Versal</td><td>Kleinbuchstaben zeigen auf die Großbuchstaben</td><td>Peitzer Fraktur Versal</td></tr></table>
<p class="cap" style="margin-top:12px;font-size:22px">Gerechnet mit skia-pathops. Eine Einheit ist 1/2048 der Schriftgröße.</p>'''))
    S.append(kit.g_familie())
    S.append(kit.g_kontur())
    S.append(kit.g_anker())
    S.append(text_slide('Was schiefging', 'Vier Fehler und ihre Korrektur', '''<div class="two"><div><ul>
<li><b>Schwarze Kästen.</b> Die erste Schrift zeigte jedes neue Zeichen als gefülltes Rechteck mit weißem Buchstaben. Die Nachzeichen-Bibliothek erwartete die Maske umgekehrt. Ein Zeichen im Code, <code>~</code>, behob es.</li>
<li><b>Ersatzschrift.</b> PowerPoint zeigte nach dem Installieren eine serifenlose Schrift. Es liest die Schriftliste nur beim Start.</li></ul></div><div><ul>
<li><b>Zu tief.</b> Die Überschrift ragte in die Zeile darunter. Am oberen Rand verankert, setzt PowerPoint die Zeile tiefer als berechnet. Unten verankert sank die Abweichung in der Vorschau von 8 auf 2 Punkt.</li>
<li><b>Knötchen im Light.</b> Die erste Fassung schützte Haarstriche mit einem Umweg und erzeugte kleine Verdickungen. Version 2.1 trägt einfach gleichmäßig ab.</li></ul></div></div>'''))
    S.append(kit.g_lokal())
    S.append(f'<div class="g" style="width:1600px;height:900px"><div class="frame"></div><img src="{TEXTBILD}" style="position:absolute;top:52px;left:50%;transform:translateX(-50%);height:796px;border:1px solid rgba(156,123,63,.5)"></div>')
    b = kit.g_beispiele().replace('style="width:1600px;height:1050px"', 'style="width:1600px;height:1050px;zoom:0.857;margin:0 auto"')
    S.append(f'<div class="g" style="width:1600px;height:900px"><div style="position:absolute;left:114px;top:0">{b}</div></div>')
    S.append(text_slide('Mitnehmen', 'Download und Lizenz', f'''<div class="two"><div><ul>
<li>Alle acht Schnitte als TTF und WOFF2, die Bauskripte, die Maske der neun Buchstaben und diese Unterlagen liegen auf GitHub.</li>
<li>Die Schrift steht unter der <b>SIL Open Font License 1.1</b>. Sie darf frei genutzt, verändert und weitergegeben werden, auch gewerblich. Einzeln verkauft werden darf sie nicht.</li>
<li>Grundlage: UnifrakturMaguntia von j. „mach“ wust, nach der Mainzer Fraktur von Peter Wiegel.</li></ul></div>
<div style="text-align:center;padding-top:30px"><span class="duo" data-t="Danke" style="font-size:190px;line-height:1.1;--ink:#FBF3DF">Danke</span>
<div style="font-family:Inter;font-weight:600;font-size:28px;margin-top:30px;color:var(--gold)">{REPO}</div>
<div class="cap" style="margin-top:14px">Matthias Nattke und Uwe Ackermann, gebaut zusammen mit Claude</div></div></div>''', dark=True))
    n = len(S)
    html = ''.join(f'<section class="slide">{s}<div class="pg">{i + 1} / {n}</div></section>' for i, s in enumerate(S))
    html = html.replace('<div class="pg">1 / ', '<div class="pg" style="display:none">1 / ')
    return f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Peitzer Fraktur – Der Weg der Entstehung</title><style>{kit.CSS}{SCSS}</style></head><body>{html}</body></html>', n

# ------------------------------------------------------------------ Bericht
RCSS = '''
@page{size:A4;margin:22mm 20mm 22mm 20mm}
body{font-size:11.4pt;line-height:1.46;background:#fff}
h1{font-family:'Peitzer Fraktur';font-weight:400;font-size:42pt;line-height:1.05;margin:0}
h2{font-family:'Peitzer Fraktur';font-weight:400;font-size:21pt;line-height:1.5;margin:12pt 0 2pt;break-after:avoid;color:var(--ink)}
h3{font-family:Inter;font-weight:600;font-size:8.6pt;letter-spacing:.13em;text-transform:uppercase;color:var(--gold2);margin:12pt 0 3pt;break-after:avoid}
p{margin:0 0 7pt;text-align:left;hyphens:auto}
ul{margin:0 0 7pt 15pt}li{margin-bottom:3pt}
.lead{font-size:13pt;line-height:1.42;font-style:italic;color:var(--mute)}
figure{margin:10pt 0 12pt;break-inside:avoid}
figcaption{font-size:9.4pt;color:var(--mute);margin-top:4pt;font-style:italic}
figcaption{text-align:center}
table{border-collapse:collapse;width:100%;font-size:10pt;margin:6pt 0 10pt;break-inside:avoid}
th{font-family:Inter;font-weight:600;font-size:7.6pt;letter-spacing:.1em;text-transform:uppercase;color:var(--gold2);text-align:left;padding:4pt 6pt;border-bottom:1.4pt solid var(--gold)}
td{padding:4pt 6pt;border-bottom:.6pt solid rgba(156,123,63,.4);vertical-align:top}
td.n,th.n{text-align:right;font-family:Inter;font-variant-numeric:tabular-nums;font-size:9pt}
code{font-family:'DejaVu Sans Mono',monospace;font-size:8.6pt;background:rgba(156,123,63,.14);padding:0 3pt;border-radius:2pt}
.cover{height:238mm;display:flex;flex-direction:column;justify-content:center;text-align:center;break-after:page}
.box{background:#FBF3DF;border:1px solid rgba(156,123,63,.5);padding:9pt 12pt;margin:8pt 0 10pt;break-inside:avoid}
a{color:var(--red);text-decoration:none}
'''
IMG = {'g_weg': '03-weg', 'g_vergleich': '04-vergleich', 'g_zeichensatz': '08-zeichensatz', 'g_gewichte': '05-strichstaerken',
       'g_familie': '02-familie', 'g_kontur': '06-zweifarbig', 'g_anker': '09-powerpoint', 'g_lokal': '10-lokal'}
def fig(name, caption):
    datei = next(f for f in (f'{IMG[name]}.jpg', f'{IMG[name]}.png', f'{IMG[name]}.webp') if os.path.exists(os.path.join(BILDER, f)))
    return f'<figure><img src="file://{os.path.abspath(BILDER)}/{datei}" style="width:124mm;display:block;margin:0 auto;border:1px solid rgba(156,123,63,.5)"><figcaption>{caption}</figcaption></figure>'

def report():
    b = f'''
<div class="cover"><div class="lab" style="font-size:9pt">Bericht · Version 2.3 · 18. Dezember 2026</div>
<div style="margin:16pt 0 6pt"><span class="duo" data-t="Peitzer Fraktur" style="font-size:66pt;line-height:1.1">Peitzer Fraktur</span></div>
<div class="fr" style="font-size:24pt">Der Weg der Entstehung</div>
<div class="rule" style="margin:22pt 60pt"></div>
<p class="lead" style="text-align:center;max-width:120mm;margin:0 auto">Wie aus neun Buchstaben eines Bildes eine freie Schriftfamilie in acht Schnitten wurde.</p>
<p style="text-align:center;margin-top:26pt">Matthias Nattke und Uwe Ackermann<br><span style="color:var(--mute)">gebaut zusammen mit Claude</span></p>
<p style="text-align:center;font-family:Inter;font-size:9pt;color:var(--gold2);margin-top:8pt">{REPO}</p></div>

<h2>Zusammenfassung</h2>
<p class="lead">Die Peitzer Fraktur ist eine Abwandlung der freien Schrift UnifrakturMaguntia. Neun Buchstaben, c, e, G, h, i, n, s, t und u, sind nach einem gerasterten Schriftzug neu gezeichnet. Die übrigen Zeichen stammen aus der Grundschrift und wurden in der Strichstärke angeglichen.</p>
<ul><li>Acht Schnitte: Light, Regular, Bold, Italic, Bold Italic, Kontur, Versal und Text, mit je 288 Zeichen (bis Version 2.1 waren es 270).</li>
<li>Regular enthält die nachgezeichneten Formen. Alle anderen Schnitte sind daraus berechnet; im Schnitt Text sind zudem 30 Buchstaben neu konstruiert.</li>
<li>Die Schrift steht unter der SIL Open Font License 1.1 und liegt samt Bauskripten auf GitHub.</li>
<li>Die Vorlage, aus der der Schriftzug stammt, ist privat und nicht Teil der Veröffentlichung. Die Schrift lässt sich trotzdem vollständig aus den veröffentlichten Quellen neu bauen.</li></ul>

<h2>1 Ausgangslage</h2>
<p>In einer privaten Vorlage stand ein einzelnes Wort in Fraktur. Es lag nur als Bild vor, etwa 415 Pixel breit und 100 Pixel hoch, mit dunkler Kontur, goldener Innenfläche und einem weichen Schatten. Die Vorlage sollte bearbeitbar werden, und die Schrift sollte sich für andere Wörter weiterverwenden lassen.</p>
<p>Zuerst wurde nach der Schrift gesucht. Elf freie Frakturschriften wurden mit dem Schriftzug verglichen: UnifrakturMaguntia, UnifrakturCook, Pirata One, Grenze Gotisch, New Rocker, Jacquard 24, Jacquarda Bastarda 9, Manufacturing Consent, Texturina, Fruktur und Germania One. Bei Adobe Fonts stehen 75 Familien in der Klasse Fraktur. Zwei davon, Blonde Fraktur und Eskapade Fraktur, wurden mit dem Wort gesetzt und angesehen. Keine passte.</p>
<p>Am nächsten kam UnifrakturMaguntia. Der Typ stimmt, die Details nicht. Auch die Breiten des Schriftzugs passten zu keiner Schrift. Vermutlich wurde er nie aus einer Schriftdatei gesetzt. Kommerzielle Frakturschriften außerhalb von Adobe Fonts, etwa Fette Fraktur, wurden nicht geprüft.</p>

<h2>2 Der Weg im Überblick</h2>
{fig('g_weg', "Abbildung 1: Fünf Schritte vom Bild zur Familie. Das Rasterbild ist aus der fertigen Schrift nachgestellt.")}

<h2>3 Nachzeichnen</h2>
<h3>Maske</h3>
<p>Der Ausschnitt mit dem Schriftzug wurde sechsfach vergrößert und leicht weichgezeichnet. Pixel mit einem Grauwert unter 120 gelten als Kontur. Die Kontur allein ergäbe hohle Buchstaben. Deshalb wird jede Fläche, die von der Kontur eingeschlossen ist, einzeln geprüft: Liegt ihr mittlerer Grauwert unter 222, ist sie goldene Innenfläche und wird gefüllt. Ist sie heller, ist sie Papier und bleibt offen, wie die Öffnung im e. Der Schatten liegt außerhalb der Kontur und fällt dabei von selbst weg.</p>
<figure><div style="border:1px solid rgba(156,123,63,.5);padding:8pt 12pt;text-align:center;background:#fff"><img src="{MASK}" style="width:128mm"></div>
<figcaption>Abbildung 2: Die Maske der neun Buchstaben, alphabetisch geordnet. Sie ist die einzige Quelle für die neuen Formen und liegt im Repository.</figcaption></figure>
<h3>Vektoren</h3>
<p>Die Bibliothek potrace legt Kurven um jede Form der Maske. Das Ergebnis sind kubische Kurven. TrueType verlangt quadratische, also werden sie umgerechnet, mit höchstens zwei Einheiten Abweichung. Der i-Punkt ist in der Maske ein eigener Fleck und wird dem nächsten Stamm zugeordnet.</p>
<h3>Maßstab und Dickten</h3>
<p>Das n der Maske ist 347 Pixel hoch, das n der Grundschrift reicht von −40 bis 1037 Einheiten. Daraus folgt der Maßstab von 3,10 Einheiten je Pixel. Die Grundlinie liegt 40 Einheiten über der Unterkante des n. Jeder Buchstabe erhält links und rechts 45 Einheiten Abstand. Die Grundschrift hat rund 55, der Schriftzug war enger gesetzt.</p>
<table><tr><th>Buchstabe</th><th class="n">Punkte</th><th class="n">Konturen</th><th class="n">Breite neu</th><th class="n">Breite Grundschrift</th></tr>
<tr><td>c</td><td class="n">77</td><td class="n">1</td><td class="n">667</td><td class="n">726</td></tr><tr><td>e</td><td class="n">93</td><td class="n">2</td><td class="n">655</td><td class="n">741</td></tr>
<tr><td>G</td><td class="n">333</td><td class="n">2</td><td class="n">1552</td><td class="n">1577</td></tr><tr><td>h</td><td class="n">152</td><td class="n">1</td><td class="n">841</td><td class="n">908</td></tr>
<tr><td>i</td><td class="n">83</td><td class="n">2</td><td class="n">587</td><td class="n">559</td></tr><tr><td>n</td><td class="n">134</td><td class="n">1</td><td class="n">1058</td><td class="n">1032</td></tr>
<tr><td>s</td><td class="n">129</td><td class="n">1</td><td class="n">891</td><td class="n">855</td></tr><tr><td>t</td><td class="n">106</td><td class="n">1</td><td class="n">642</td><td class="n">633</td></tr>
<tr><td>u</td><td class="n">149</td><td class="n">1</td><td class="n">1077</td><td class="n">1032</td></tr></table>
{fig('g_vergleich', "Abbildung 3: Grundschrift und Peitzer Fraktur im selben Wort, darunter die neun Buchstaben übereinandergelegt.")}

<h2>4 Einbau in die Grundschrift</h2>
<p>Die neun Buchstaben ersetzen ihre Vorgänger in UnifrakturMaguntia. Drei Dinge mussten dabei angepasst werden.</p>
<ul><li><b>Ligaturen.</b> Die Grundschrift ersetzt Buchstabenfolgen wie ch, ck, tz oder fi durch eigene Verbundzeichen. Dort wäre wieder die alte Form erschienen. 38 von 65 Ligaturregeln enthielten einen der neun Buchstaben und wurden entfernt.</li>
<li><b>Umlaut.</b> Das ü ist in der Grundschrift eine eigene Zeichnung. Es wurde aus dem neuen u und den beiden alten Punkten neu zusammengesetzt. Akzentbuchstaben, die die Grundschrift aus Teilen zusammensetzt, etwa é, è, ê, ñ, ú, übernehmen die neuen Formen von selbst. Sechs eigens gezeichnete Zeichen haben noch die alte Grundform: ë, ì, í, î, ï und š.</li>
<li><b>Name.</b> Die Lizenz der Grundschrift reserviert den Namen UnifrakturMaguntia. Abwandlungen brauchen einen eigenen Namen. Peitz ist der Ort, an dem die Schrift entstand.</li></ul>
{fig('g_zeichensatz', "Abbildung 4: Auswahl aus dem Zeichensatz. Rot markiert sind die neu gezeichneten Buchstaben.")}

<h2>5 Die Familie</h2>
<p>Die nachgezeichneten Buchstaben waren etwas kräftiger als die Grundschrift: Der Stamm des n misst 212 Einheiten statt 203. Deshalb wurden zuerst alle übernommenen Zeichen um 6 Einheiten je Seite verstärkt. Das ist der Schnitt Regular. Alle weiteren Schnitte sind daraus berechnet. Das Versetzen der Umrisse übernimmt die Bibliothek skia-pathops.</p>
<table><tr><th>Schnitt</th><th>Entstehung</th><th class="n">Stamm des n</th></tr>
<tr><td>Light</td><td>Umriss 20 Einheiten je Seite nach innen. Bei 9 von 270 Zeichen weniger, weil sie sonst aufgebrochen wären oder ein Teil verloren hätten.</td><td class="n">172</td></tr>
<tr><td>Regular</td><td>Neun Buchstaben nachgezeichnet, übrige Zeichen 6 Einheiten je Seite verstärkt.</td><td class="n">212</td></tr>
<tr><td>Bold</td><td>Umriss 20 Einheiten je Seite nach außen. Die Dickten wachsen um 40 Einheiten mit.</td><td class="n">254</td></tr>
<tr><td>Italic, Bold Italic</td><td>Regular und Bold, um 10 Grad schräggestellt. Fraktur kennt keine echte Kursive.</td><td class="n"></td></tr>
<tr><td>Kontur</td><td>Ring um den Umriss, 12 Einheiten nach außen und 26 nach innen. Dickten wie Regular.</td><td class="n"></td></tr>
<tr><td>Versal</td><td>Kleinbuchstaben zeigen auf die Großbuchstaben. In Fraktur nur für einzelne Wörter sinnvoll.</td><td class="n"></td></tr></table>
{fig('g_gewichte', "Abbildung 5: Das n in den drei Gewichten.")}
{fig('g_familie', "Abbildung 6: Die Familie, hier schon mit dem Schnitt Text aus Version 2.3.")}
<p>Regular, Bold, Italic und Bold Italic bilden eine Familie und lassen sich in Textprogrammen mit den Schaltflächen für Fett und Kursiv umschalten. Light, Kontur und Versal erscheinen als eigene Einträge im Schriftmenü. Unterstreichen ist kein Schnitt. Lage und Stärke der Linie sind in jeder Datei passend zum Gewicht hinterlegt.</p>

<h2>6 Zweifarbiger Satz</h2>
<p>Der Schriftzug war zweifarbig. Eine gewöhnliche Schriftdatei kennt nur eine Farbe. Der Schnitt Kontur löst das mit zwei Lagen: Regular in Gold liegt hinten, Kontur in Dunkelbraun darüber. Weil beide dieselben Buchstabenbreiten haben, liegen sie deckungsgleich. In einer einzigen Lage geht es auch, mit Goldfüllung und der Textkontur des Programms. Der Rand wirkt dann etwas anders, weil Programme die Kontur mittig auf den Umriss zeichnen.</p>
{fig('g_kontur', "Abbildung 7: Zwei Lagen ergeben die zweifarbige Schrift.")}

<h2>7 Was schiefging</h2>
<table><tr><th>Fehler</th><th>Ursache</th><th>Korrektur</th></tr>
<tr><td>Jedes neue Zeichen erschien als schwarzes Rechteck mit weißem Buchstaben.</td><td>Die Nachzeichen-Bibliothek erwartet die Maske umgekehrt: Sie zeichnete den Hintergrund nach.</td><td>Maske vor der Übergabe umkehren.</td></tr>
<tr><td>PowerPoint zeigte nach dem Installieren eine serifenlose Ersatzschrift.</td><td>PowerPoint liest die Schriftliste nur beim Start.</td><td>Programm beenden und neu öffnen.</td></tr>
<tr><td>Die Überschrift ragte in die Zeile darunter.</td><td>Die Lage war aus den Maßen der Schriftdatei berechnet und am oberen Rand des Textfelds verankert. PowerPoint setzt die Zeile dort tiefer.</td><td>Textfeld an der Unterkante verankern. In der Vorschau sank die Abweichung von etwa 8 auf 2 Punkt.</td></tr>
<tr><td>Light hatte in Version 2.0 kleine Verdickungen an den Haarstrichen.</td><td>Haarstriche sollten in voller Stärke bleiben und wurden dafür getrennt behandelt und wieder angefügt. Die Nahtstellen blieben sichtbar.</td><td>Version 2.1 trägt gleichmäßig ab und nimmt nur bei 9 Zeichen weniger.</td></tr></table>
{fig('g_anker', "Abbildung 8: Die Verankerung des Textfelds entscheidet über die Höhenlage.")}
<div class="box"><b>Nicht geprüft:</b> Die Schrift wurde in PowerPoint für Mac und in der Schriftsammlung von macOS gesehen. Windows, Word, Affinity und Adobe-Programme wurden nicht getestet. Ob die Überschrift nach der Korrektur auch in PowerPoint richtig sitzt, ist noch nicht bestätigt.</div>

<h2>8 Grenzen</h2>
<ul><li>Nur neun Buchstaben gehen auf den Schriftzug zurück. Alle anderen Formen sind UnifrakturMaguntia.</li>
<li>Die Konturen sind etwas grob, weil die Vorlage nur rund 100 Pixel hoch war.</li>
<li>Light und Bold sind berechnet, nicht gezeichnet. Ein Schriftgestalter würde Strichkontrast und Innenräume von Hand ausgleichen.</li>
<li>Die Herkunft des Schriftzugs ist unbekannt. Unter den geprüften Schriften fand sich keine Übereinstimmung.</li>
<li>Die Ligaturen ch, ck und tz sind seit Version 2.2 wieder da, aber aus Einzelformen zusammengeschoben. Weitere Ligaturen mit den neun Buchstaben fehlen.</li></ul>

<h2>9 Version 2.2: drei Peitzer Eigenheiten</h2>
<p>Am 16. Dezember 2026 kamen drei Ergänzungen dazu, die mit dem Ort zu tun haben. Jeder Schnitt hat seitdem 288 Zeichen; die vorhandenen Zeichen blieben unverändert. Die Abschnitte 1 bis 8 beschreiben den Weg bis Version 2.1.</p>
<ul><li><b>Niedersorbische Buchstaben.</b> č, ć, ě, ł, ń, ŕ, ś und ź, klein und groß. Die Akzente stammen aus vorhandenen Zeichen der Grundschrift und sitzen über den neuen Grundformen; ł und Ł haben einen Schrägstrich durch den Stamm. Damit lassen sich Namen wie Picnjo, Chóśebuz und Błota setzen.</li>
<li><b>Ligaturen.</b> ch, ck und tz sind aus den neuen Einzelformen zusammengesetzt: Der zweite Buchstabe rückt heran, bis sich die Formen leicht überlappen. Die Regeln sind wieder eingetragen, ſch folgt mit.</li>
<li><b>Zierstücke.</b> Ein Karpfen (U+E000) und der Peitzer Festungsturm (U+E001), beide vereinfacht aus Grundformen gezeichnet, der Turm nach einem Foto.</li></ul>
{fig('g_lokal', "Abbildung 9: Die drei Ergänzungen der Version 2.2.")}
<div class="box"><b>Grenzen der Ergänzungen:</b> Die sorbischen Buchstaben hat kein Muttersprachler geprüft, der Strich im Ł ist knapp. Die Ligaturen sind zusammengeschoben, nicht gezeichnet. Im Schnitt Italic stehen die Zierstücke schräg.</div>

<h2>10 Version 2.3: der Lese-Schnitt Text</h2>
<p>Am 18. Dezember 2026 kam ein achter Schnitt dazu. Er ist für kleine Größen am Bildschirm gedacht, etwa Vorspann, Zitate und Bildunterschriften, und entsteht aus dem Schnitt Regular. Die sieben anderen Schnitte blieben unverändert.</p>
<ul><li><b>Kontrast und Laufweite.</b> Die Stämme sind um 22 Einheiten je Seite schmaler; der Stamm des n misst rund 168 statt 212 Einheiten. Haarstriche behalten ihre Stärke: Teile, die dünner als 70 Einheiten sind, bleiben ganz erhalten, Teile bis 120 Einheiten verlieren die Hälfte. Jedes Zeichen hat 22 Einheiten mehr Abstand.</li>
<li><b>Neue Buchstaben.</b> Die Großbuchstaben A bis Z und die Kleinbuchstaben k, x, y und z sind neu konstruiert: Eine simulierte Breitfeder, 35 Grad schräg gehalten, fährt Linienzüge ab. Bögen sind geknickt statt rund. 41 Akzentbuchstaben übernehmen den Akzent der alten Zeichnung.</li>
<li><b>Unterschneidung.</b> Für 580 Buchstabenpaare ist der Abstand aus den Umrissen gemessen und verringert.</li></ul>
<figure><img src="{TEXTBILD}" style="width:128mm;display:block;margin:0 auto;border:1px solid rgba(156,123,63,.5)"><figcaption>Abbildung 10: Der Schnitt Text neben dem Schnitt Regular in drei Größen.</figcaption></figure>
<div class="box"><b>Grenzen des Schnitts Text:</b> Die Großbuchstaben sind eher eine gebrochene Antiqua als Fraktur. Die Formen sind berechnet und nicht von Hand ausgeglichen. ck und tz stehen nebeneinander statt als Ligatur. Bei acht Zeichen griff eine einfachere Ersatzrechnung. Geprüft wurde der Schnitt nur im Browser.</div>

<h2>11 Dateien und Lizenz</h2>
<table><tr><th>Ordner</th><th>Inhalt</th></tr>
<tr><td><code>fonts/ttf</code>, <code>fonts/webfonts</code></td><td>Acht Schnitte als TTF und WOFF2</td></tr>
<tr><td><code>sources</code></td><td>Maske der neun Buchstaben, Grundschrift UnifrakturMaguntia mit Lizenz</td></tr>
<tr><td><code>scripts</code></td><td>Fünf Schritte: Maske aus Bild, Nachzeichnen, Familie bauen, Webfonts, Schnitt Text</td></tr>
<tr><td><code>specimens</code>, <code>docs</code></td><td>Grafiken, dieser Bericht und die Präsentation</td></tr></table>
<p>Die Schrift steht wie ihre Grundlage unter der SIL Open Font License 1.1. Sie darf frei genutzt, eingebettet, verändert und weitergegeben werden, auch gewerblich. Einzeln verkauft werden darf sie nicht, und Abwandlungen müssen unter derselben Lizenz bleiben. UnifrakturMaguntia stammt von j. „mach“ wust und beruht auf der Mainzer Fraktur von Peter Wiegel.</p>
<p>Werkzeuge: Python mit fontTools, potracer, skia-pathops, OpenCV und Pillow. Grafiken und PDFs sind mit HTML und Chrome erzeugt.</p>
'''
    return f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Peitzer Fraktur – Bericht</title><style>{kit.CSS}{RCSS}</style></head><body>{b}</body></html>'

if __name__ == '__main__':
    with sync_playwright() as p:
        br = p.chromium.launch()
        html, n = slides(); html = kit.uebersetzen(html); open(f'{OUT}/folien.html', 'w').write(html)
        pg = br.new_page(viewport={'width': 1600, 'height': 900}); pg.goto(f'file://{OUT}/folien.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
        pg.pdf(path=f'{OUT}/{PDF_FOLIEN}', width='1600px', height='900px', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'}); pg.close()
        open(f'{OUT}/bericht.html', 'w').write(kit.uebersetzen(report()))
        pg = br.new_page(viewport={'width': 794, 'height': 1123}); pg.goto(f'file://{OUT}/bericht.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
        pg.pdf(path=f'{OUT}/{PDF_BERICHT}', format='A4', print_background=True, display_header_footer=True, header_template='<span></span>',
               footer_template=kit.uebersetzen('<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5pt;color:#9C7B3F;padding:0 20mm;display:flex;justify-content:space-between"><span>Peitzer Fraktur · Der Weg der Entstehung</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'),
               margin={'top': '22mm', 'bottom': '22mm', 'left': '20mm', 'right': '20mm'}); pg.close()
        br.close(); print('slides', n)
