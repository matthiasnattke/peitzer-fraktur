"""English texts for the graphics, the slides and the report.

SEG: block texts (paragraphs, list items, table cells, headings, captions),
     keyed by their German wording.  ROH: other strings, replaced literally.
Used by kit.uebersetzen() when kit.SPRACHE is 'en'.
"""
SEG = {
    'Peitzer Fraktur – Bericht':
        'Peitzer Fraktur – Report',
    'Bericht · Version 2.2 · 16. Dezember 2026':
        'Report · version 2.2 · 16 December 2026',
    'Wie aus neun Buchstaben eines Bildes eine freie Schriftfamilie in sieben Schnitten wurde.':
        'How nine letters from an image became a free type family in seven styles.',
    'Matthias Nattke und Uwe Ackermann<br><span style="color:var(--mute)">gebaut zusammen mit Claude</span>':
        'Matthias Nattke and Uwe Ackermann<br><span style="color:var(--mute)">built together with Claude</span>',
    'Zusammenfassung':
        'Summary',
    'Die Peitzer Fraktur ist eine Abwandlung der freien Schrift UnifrakturMaguntia. Neun Buchstaben, c, e, G, h, i, n, s, t und u, sind nach einem gerasterten Schriftzug neu gezeichnet. Die übrigen Zeichen stammen aus der Grundschrift und wurden in der Strichstärke angeglichen.':
        'Peitzer Fraktur is a derivative of the free typeface UnifrakturMaguntia. Nine letters, c, e, G, h, i, n, s, t and u, were redrawn from a rasterised piece of lettering. The remaining glyphs come from the base font and were adjusted in stroke weight.',
    'Sieben Schnitte: Light, Regular, Bold, Italic, Bold Italic, Kontur und Versal, mit je 288 Zeichen (bis Version 2.1 waren es 270).':
        'Seven styles: Light, Regular, Bold, Italic, Bold Italic, Kontur (outline) and Versal (capitals), each with 288 glyphs (270 up to version 2.1).',
    'Nur Regular enthält gezeichnete Formen. Alle anderen Schnitte sind daraus berechnet.':
        'Only Regular contains drawn shapes. All other styles are computed from it.',
    'Die Schrift steht unter der SIL Open Font License 1.1 und liegt samt Bauskripten auf GitHub.':
        'The typeface is released under the SIL Open Font License 1.1 and is on GitHub together with the build scripts.',
    'Die Vorlage, aus der der Schriftzug stammt, ist privat und nicht Teil der Veröffentlichung. Die Schrift lässt sich trotzdem vollständig aus den veröffentlichten Quellen neu bauen.':
        'The template the lettering came from is private and not part of the release. The typeface can nevertheless be rebuilt completely from the published sources.',
    '1 Ausgangslage':
        '1 Starting point',
    'In einer privaten Vorlage stand ein einzelnes Wort in Fraktur. Es lag nur als Bild vor, etwa 415 Pixel breit und 100 Pixel hoch, mit dunkler Kontur, goldener Innenfläche und einem weichen Schatten. Die Vorlage sollte bearbeitbar werden, und die Schrift sollte sich für andere Wörter weiterverwenden lassen.':
        'A private template contained a single word set in Fraktur. It existed only as an image, about 415 pixels wide and 100 pixels high, with a dark outline, a golden inner area and a soft shadow. The template was to become editable, and the type was to be reusable for other words.',
    'Zuerst wurde nach der Schrift gesucht. Elf freie Frakturschriften wurden mit dem Schriftzug verglichen: UnifrakturMaguntia, UnifrakturCook, Pirata One, Grenze Gotisch, New Rocker, Jacquard 24, Jacquarda Bastarda 9, Manufacturing Consent, Texturina, Fruktur und Germania One. Bei Adobe Fonts stehen 75 Familien in der Klasse Fraktur. Zwei davon, Blonde Fraktur und Eskapade Fraktur, wurden mit dem Wort gesetzt und angesehen. Keine passte.':
        'The first step was to look for the typeface. Eleven free Fraktur typefaces were compared with the lettering: UnifrakturMaguntia, UnifrakturCook, Pirata One, Grenze Gotisch, New Rocker, Jacquard 24, Jacquarda Bastarda 9, Manufacturing Consent, Texturina, Fruktur and Germania One. Adobe Fonts lists 75 families in the class Fraktur. Two of them, Blonde Fraktur and Eskapade Fraktur, were set with the word and inspected. None matched.',
    'Am nächsten kam UnifrakturMaguntia. Der Typ stimmt, die Details nicht. Auch die Breiten des Schriftzugs passten zu keiner Schrift. Vermutlich wurde er nie aus einer Schriftdatei gesetzt. Kommerzielle Frakturschriften außerhalb von Adobe Fonts, etwa Fette Fraktur, wurden nicht geprüft.':
        'UnifrakturMaguntia came closest. The type is right, the details are not. The widths of the lettering did not match any typeface either. It was probably never set from a font file. Commercial Fraktur typefaces outside Adobe Fonts, such as Fette Fraktur, were not checked.',
    '2 Der Weg im Überblick':
        '2 The process at a glance',
    'Abbildung 1: Fünf Schritte vom Bild zur Familie. Das Rasterbild ist aus der fertigen Schrift nachgestellt.':
        'Figure 1: Five steps from image to family. The raster image is recreated from the finished typeface.',
    '3 Nachzeichnen':
        '3 Tracing',
    'Maske':
        'Mask',
    'Der Ausschnitt mit dem Schriftzug wurde sechsfach vergrößert und leicht weichgezeichnet. Pixel mit einem Grauwert unter 120 gelten als Kontur. Die Kontur allein ergäbe hohle Buchstaben. Deshalb wird jede Fläche, die von der Kontur eingeschlossen ist, einzeln geprüft: Liegt ihr mittlerer Grauwert unter 222, ist sie goldene Innenfläche und wird gefüllt. Ist sie heller, ist sie Papier und bleibt offen, wie die Öffnung im e. Der Schatten liegt außerhalb der Kontur und fällt dabei von selbst weg.':
        'The crop with the lettering was enlarged six times and slightly blurred. Pixels with a grey value below 120 count as outline. The outline alone would give hollow letters. Therefore every area enclosed by the outline is checked individually: if its mean grey value is below 222, it is golden inner area and is filled. If it is lighter, it is paper and stays open, like the counter of the e. The shadow lies outside the outline and drops out by itself.',
    'Abbildung 2: Die Maske der neun Buchstaben, alphabetisch geordnet. Sie ist die einzige Quelle für die neuen Formen und liegt im Repository.':
        'Figure 2: The mask of the nine letters in alphabetical order. It is the only source for the new shapes and is in the repository.',
    'Vektoren':
        'Vectors',
    'Die Bibliothek potrace legt Kurven um jede Form der Maske. Das Ergebnis sind kubische Kurven. TrueType verlangt quadratische, also werden sie umgerechnet, mit höchstens zwei Einheiten Abweichung. Der i-Punkt ist in der Maske ein eigener Fleck und wird dem nächsten Stamm zugeordnet.':
        'The library potrace fits curves around every shape of the mask. The result is cubic curves. TrueType requires quadratic ones, so they are converted with a deviation of at most two units. In the mask the dot of the i is a separate blob and is assigned to the nearest stem.',
    'Maßstab und Dickten':
        'Scale and widths',
    'Das n der Maske ist 347 Pixel hoch, das n der Grundschrift reicht von −40 bis 1037 Einheiten. Daraus folgt der Maßstab von 3,10 Einheiten je Pixel. Die Grundlinie liegt 40 Einheiten über der Unterkante des n. Jeder Buchstabe erhält links und rechts 45 Einheiten Abstand. Die Grundschrift hat rund 55, der Schriftzug war enger gesetzt.':
        'The n of the mask is 347 pixels high; the n of the base font extends from −40 to 1037 units. This gives a scale of 3.10 units per pixel. The baseline lies 40 units above the bottom edge of the n. Every letter gets 45 units of side bearing on the left and right. The base font has about 55; the lettering was set more tightly.',
    'Buchstabe':
        'Letter',
    'Punkte':
        'Points',
    'Konturen':
        'Contours',
    'Breite neu':
        'New width',
    'Breite Grundschrift':
        'Width in base font',
    'Abbildung 3: Grundschrift und Peitzer Fraktur im selben Wort, darunter die neun Buchstaben übereinandergelegt.':
        'Figure 3: Base font and Peitzer Fraktur in the same word, with the nine letters overlaid below.',
    '4 Einbau in die Grundschrift':
        '4 Integration into the base font',
    'Die neun Buchstaben ersetzen ihre Vorgänger in UnifrakturMaguntia. Drei Dinge mussten dabei angepasst werden.':
        'The nine letters replace their predecessors in UnifrakturMaguntia. Three things had to be adjusted.',
    '<b>Ligaturen.</b> Die Grundschrift ersetzt Buchstabenfolgen wie ch, ck, tz oder fi durch eigene Verbundzeichen. Dort wäre wieder die alte Form erschienen. 38 von 65 Ligaturregeln enthielten einen der neun Buchstaben und wurden entfernt.':
        '<b>Ligatures.</b> The base font replaces letter sequences such as ch, ck, tz or fi with dedicated ligature glyphs. The old shape would have reappeared there. 38 of 65 ligature rules contained one of the nine letters and were removed.',
    '<b>Umlaut.</b> Das ü ist in der Grundschrift eine eigene Zeichnung. Es wurde aus dem neuen u und den beiden alten Punkten neu zusammengesetzt. Akzentbuchstaben, die die Grundschrift aus Teilen zusammensetzt, etwa é, è, ê, ñ, ú, übernehmen die neuen Formen von selbst. Sechs eigens gezeichnete Zeichen haben noch die alte Grundform: ë, ì, í, î, ï und š.':
        '<b>Umlaut.</b> In the base font the ü is a drawing of its own. It was rebuilt from the new u and the two old dots. Accented letters that the base font composes from parts, such as é, è, ê, ñ, ú, pick up the new shapes automatically. Six separately drawn glyphs still have the old base shape: ë, ì, í, î, ï and š.',
    '<b>Name.</b> Die Lizenz der Grundschrift reserviert den Namen UnifrakturMaguntia. Abwandlungen brauchen einen eigenen Namen. Peitz ist der Ort, an dem die Schrift entstand.':
        '<b>Name.</b> The licence of the base font reserves the name UnifrakturMaguntia. Derivatives need a name of their own. Peitz is the town where the typeface was made.',
    'Abbildung 4: Auswahl aus dem Zeichensatz. Rot markiert sind die neu gezeichneten Buchstaben.':
        'Figure 4: Selection from the character set. The redrawn letters are marked in red.',
    '5 Die Familie':
        '5 The family',
    'Die nachgezeichneten Buchstaben waren etwas kräftiger als die Grundschrift: Der Stamm des n misst 212 Einheiten statt 203. Deshalb wurden zuerst alle übernommenen Zeichen um 6 Einheiten je Seite verstärkt. Das ist der Schnitt Regular. Alle weiteren Schnitte sind daraus berechnet. Das Versetzen der Umrisse übernimmt die Bibliothek skia-pathops.':
        'The traced letters were slightly heavier than the base font: the stem of the n measures 212 units instead of 203. So all inherited glyphs were first emboldened by 6 units per side. This is the Regular style. All further styles are computed from it. The offsetting of the outlines is done by the library skia-pathops.',
    'Schnitt':
        'Style',
    'Entstehung':
        'How it is made',
    'Stamm des n':
        'Stem of the n',
    'Umriss 20 Einheiten je Seite nach innen. Bei 9 von 270 Zeichen weniger, weil sie sonst aufgebrochen wären oder ein Teil verloren hätten.':
        'Outline moved 20 units per side inwards. Less for 9 of 270 glyphs, because they would otherwise have broken apart or lost a part.',
    'Neun Buchstaben nachgezeichnet, übrige Zeichen 6 Einheiten je Seite verstärkt.':
        'Nine letters traced, remaining glyphs emboldened by 6 units per side.',
    'Umriss 20 Einheiten je Seite nach außen. Die Dickten wachsen um 40 Einheiten mit.':
        'Outline moved 20 units per side outwards. The advance widths grow by 40 units.',
    'Regular und Bold, um 10 Grad schräggestellt. Fraktur kennt keine echte Kursive.':
        'Regular and Bold, slanted by 10 degrees. Fraktur has no true italic.',
    'Ring um den Umriss, 12 Einheiten nach außen und 26 nach innen. Dickten wie Regular.':
        'A ring around the outline, 12 units outwards and 26 inwards. Advance widths as in Regular.',
    'Kleinbuchstaben zeigen auf die Großbuchstaben. In Fraktur nur für einzelne Wörter sinnvoll.':
        'Lowercase letters point to the capitals. In Fraktur only sensible for single words.',
    'Abbildung 5: Das n in den drei Gewichten.':
        'Figure 5: The n in the three weights.',
    'Abbildung 6: Alle sieben Schnitte.':
        'Figure 6: All seven styles.',
    'Regular, Bold, Italic und Bold Italic bilden eine Familie und lassen sich in Textprogrammen mit den Schaltflächen für Fett und Kursiv umschalten. Light, Kontur und Versal erscheinen als eigene Einträge im Schriftmenü. Unterstreichen ist kein Schnitt. Lage und Stärke der Linie sind in jeder Datei passend zum Gewicht hinterlegt.':
        'Regular, Bold, Italic and Bold Italic form one family and can be switched in text applications with the bold and italic buttons. Light, Kontur and Versal appear as separate entries in the font menu. Underline is not a style. Position and thickness of the line are stored in every file to match the weight.',
    '6 Zweifarbiger Satz':
        '6 Two-colour setting',
    'Der Schriftzug war zweifarbig. Eine gewöhnliche Schriftdatei kennt nur eine Farbe. Der Schnitt Kontur löst das mit zwei Lagen: Regular in Gold liegt hinten, Kontur in Dunkelbraun darüber. Weil beide dieselben Buchstabenbreiten haben, liegen sie deckungsgleich. In einer einzigen Lage geht es auch, mit Goldfüllung und der Textkontur des Programms. Der Rand wirkt dann etwas anders, weil Programme die Kontur mittig auf den Umriss zeichnen.':
        'The lettering was two-coloured. An ordinary font file knows only one colour. The Kontur style solves this with two layers: Regular in gold lies behind, Kontur in dark brown on top. Because both have the same letter widths, they coincide exactly. It also works in a single layer, with a gold fill and the text outline of the application. The edge then looks slightly different, because applications draw the outline centred on the contour.',
    'Abbildung 7: Zwei Lagen ergeben die zweifarbige Schrift.':
        'Figure 7: Two layers give the two-colour type.',
    '7 Was schiefging':
        '7 What went wrong',
    'Fehler':
        'Error',
    'Ursache':
        'Cause',
    'Korrektur':
        'Fix',
    'Jedes neue Zeichen erschien als schwarzes Rechteck mit weißem Buchstaben.':
        'Every new glyph appeared as a black rectangle with a white letter.',
    'Die Nachzeichen-Bibliothek erwartet die Maske umgekehrt: Sie zeichnete den Hintergrund nach.':
        'The tracing library expects the mask inverted: it traced the background.',
    'Maske vor der Übergabe umkehren.':
        'Invert the mask before handing it over.',
    'PowerPoint zeigte nach dem Installieren eine serifenlose Ersatzschrift.':
        'After installation PowerPoint showed a sans-serif fallback font.',
    'PowerPoint liest die Schriftliste nur beim Start.':
        'PowerPoint reads the font list only at start-up.',
    'Programm beenden und neu öffnen.':
        'Quit the application and open it again.',
    'Die Überschrift ragte in die Zeile darunter.':
        'The heading reached into the line below.',
    'Die Lage war aus den Maßen der Schriftdatei berechnet und am oberen Rand des Textfelds verankert. PowerPoint setzt die Zeile dort tiefer.':
        'The position was calculated from the metrics of the font file and anchored at the top edge of the text box. PowerPoint places the line lower there.',
    'Textfeld an der Unterkante verankern. In der Vorschau sank die Abweichung von etwa 8 auf 2 Punkt.':
        'Anchor the text box at its bottom edge. In the preview the deviation dropped from about 8 to 2 points.',
    'Light hatte in Version 2.0 kleine Verdickungen an den Haarstrichen.':
        'In version 2.0 Light had small thickenings on the hairlines.',
    'Haarstriche sollten in voller Stärke bleiben und wurden dafür getrennt behandelt und wieder angefügt. Die Nahtstellen blieben sichtbar.':
        'Hairlines were meant to keep their full weight and were therefore treated separately and joined back on. The seams remained visible.',
    'Version 2.1 trägt gleichmäßig ab und nimmt nur bei 9 Zeichen weniger.':
        'Version 2.1 removes weight evenly and takes less only for 9 glyphs.',
    'Abbildung 8: Die Verankerung des Textfelds entscheidet über die Höhenlage.':
        'Figure 8: The anchoring of the text box decides the vertical position.',
    '<b>Nicht geprüft:</b> Die Schrift wurde in PowerPoint für Mac und in der Schriftsammlung von macOS gesehen. Windows, Word, Affinity und Adobe-Programme wurden nicht getestet. Ob die Überschrift nach der Korrektur auch in PowerPoint richtig sitzt, ist noch nicht bestätigt.':
        '<b>Not tested:</b> The typeface was seen in PowerPoint for Mac and in Font Book on macOS. Windows, Word, Affinity and Adobe applications were not tested. Whether the heading also sits correctly in PowerPoint after the fix has not yet been confirmed.',
    '8 Grenzen':
        '8 Limitations',
    'Nur neun Buchstaben gehen auf den Schriftzug zurück. Alle anderen Formen sind UnifrakturMaguntia.':
        'Only nine letters go back to the lettering. All other shapes are UnifrakturMaguntia.',
    'Die Konturen sind etwas grob, weil die Vorlage nur rund 100 Pixel hoch war.':
        'The contours are somewhat coarse because the template was only about 100 pixels high.',
    'Light und Bold sind berechnet, nicht gezeichnet. Ein Schriftgestalter würde Strichkontrast und Innenräume von Hand ausgleichen.':
        'Light and Bold are computed, not drawn. A type designer would balance stroke contrast and counters by hand.',
    'Die Herkunft des Schriftzugs ist unbekannt. Unter den geprüften Schriften fand sich keine Übereinstimmung.':
        'The origin of the lettering is unknown. No match was found among the typefaces checked.',
    'Die Ligaturen ch, ck und tz sind seit Version 2.2 wieder da, aber aus Einzelformen zusammengeschoben. Weitere Ligaturen mit den neun Buchstaben fehlen.':
        'The ligatures ch, ck and tz have been back since version 2.2, but are pushed together from single shapes. Other ligatures with the nine letters are missing.',
    '10 Dateien und Lizenz':
        '10 Files and licence',
    'Ordner':
        'Folder',
    'Inhalt':
        'Contents',
    'Sieben Schnitte als TTF und WOFF2':
        'Seven styles as TTF and WOFF2',
    'Maske der neun Buchstaben, Grundschrift UnifrakturMaguntia mit Lizenz':
        'Mask of the nine letters, base font UnifrakturMaguntia with licence',
    'Vier Schritte: Maske aus Bild, Nachzeichnen, Familie bauen, Webfonts':
        'Four steps: mask from image, tracing, building the family, web fonts',
    'Grafiken, dieser Bericht und die Präsentation':
        'Graphics, this report and the slides',
    'Die Schrift steht wie ihre Grundlage unter der SIL Open Font License 1.1. Sie darf frei genutzt, eingebettet, verändert und weitergegeben werden, auch gewerblich. Einzeln verkauft werden darf sie nicht, und Abwandlungen müssen unter derselben Lizenz bleiben. UnifrakturMaguntia stammt von j. „mach“ wust und beruht auf der Mainzer Fraktur von Peter Wiegel.':
        'Like its base, the typeface is released under the SIL Open Font License 1.1. It may be used, embedded, modified and redistributed freely, also commercially. It may not be sold on its own, and derivatives must remain under the same licence. UnifrakturMaguntia is by j. “mach” wust and is based on Mainzer Fraktur by Peter Wiegel.',
    'Werkzeuge: Python mit fontTools, potracer, skia-pathops, OpenCV und Pillow. Grafiken und PDFs sind mit HTML und Chrome erzeugt.':
        'Tools: Python with fontTools, potracer, skia-pathops, OpenCV and Pillow. Graphics and PDFs were produced with HTML and Chrome.',
    'Peitzer Fraktur – Der Weg der Entstehung':
        'Peitzer Fraktur – How it was made',
    'Ausgangslage':
        'Starting point',
    'Ein Schriftzug ohne Schrift':
        'Lettering without a typeface',
    'In einer privaten Vorlage stand ein Wort in Fraktur. Es lag nur als Bild vor, rund 100 Pixel hoch.':
        'A private template contained one word in Fraktur. It existed only as an image, about 100 pixels high.',
    'Gesucht war eine Schrift, mit der sich dieses Wort und andere Wörter neu setzen lassen.':
        'The aim was a typeface with which this word and other words can be set anew.',
    'Die Vorlage selbst bleibt privat. Gezeigt werden hier nur die Buchstabenformen, die daraus entstanden sind.':
        'The template itself stays private. Only the letterforms that came out of it are shown here.',
    'Alles Folgende geschah am 15. Dezember 2026.':
        'Everything that follows happened on 15 December 2026.',
    'So grob war die Vorlage ungefähr (nachgestellt aus der fertigen Schrift)':
        'The template was roughly this coarse (recreated from the finished typeface)',
    'Die Suche':
        'The search',
    'Keine Schrift passte genau':
        'No typeface matched exactly',
    'Elf freie Frakturschriften wurden mit dem Schriftzug verglichen.':
        'Eleven free Fraktur typefaces were compared with the lettering.',
    'Bei Adobe Fonts stehen 75 Familien unter „Fraktur“. Eine klassische Fraktur wie im Schriftzug war nicht darunter.':
        'Adobe Fonts lists 75 families under “Fraktur”. A classic Fraktur like the one in the lettering was not among them.',
    'Am nächsten kam <b>UnifrakturMaguntia</b>: gleicher Typ, andere Details.':
        '<b>UnifrakturMaguntia</b> came closest: same type, different details.',
    'Vermutlich wurde der Schriftzug nie aus einer Schriftdatei gesetzt.':
        'The lettering was probably never set from a font file.',
    'Verglichen':
        'Compared',
    'Ergebnis':
        'Result',
    'nächster Treffer, wird Grundlage':
        'closest match, becomes the base',
    'zu fett, andere Formen':
        'too heavy, different shapes',
    'keine Fraktur im engeren Sinn':
        'not Fraktur in the strict sense',
    'Textura oder Zierschrift':
        'Textura or display type',
    'Adobe: Blonde Fraktur, Eskapade Fraktur':
        'Adobe: Blonde Fraktur, Eskapade Fraktur',
    'modern oder kalligrafisch':
        'modern or calligraphic',
    'Der Weg':
        'The process',
    'Rasterbild':
        'Raster image',
    'Ein Schriftzug, den es nur als Bild gab (hier nachgestellt)':
        'Lettering that existed only as an image (recreated here)',
    'Kontur per Schwellwert, goldene Innenflächen gefüllt':
        'Outline by threshold, golden inner areas filled',
    '333 Punkte beschreiben das G':
        '333 points describe the G',
    'Einbau':
        'Integration',
    'Neun neue Buchstaben in UnifrakturMaguntia':
        'Nine new letters in UnifrakturMaguntia',
    'Familie':
        'Family',
    'Light, Bold, Italic, Kontur und Versal berechnet':
        'Light, Bold, Italic, Kontur and Versal computed',
    'Schritt 1 und 2':
        'Steps 1 and 2',
    'Aus zwei Farben wird eine Fläche':
        'Two colours become one shape',
    'Der Schriftzug hatte eine dunkle Kontur und eine goldene Innenfläche. Eine Schrift braucht eine geschlossene Form. Die Kontur entsteht per Schwellwert. Jede Fläche, die sie einschließt, wird gefüllt, wenn sie dunkler ist als das Papier. Echte Öffnungen wie im e bleiben frei.':
        'The lettering had a dark outline and a golden inner area. A font needs a closed shape. The outline is obtained by thresholding. Every area it encloses is filled if it is darker than the paper. Real openings such as the one in the e stay open.',
    'Die Maske der neun Buchstaben, alphabetisch geordnet und sechsfach vergrößert berechnet. Aus ihr lässt sich die Schrift vollständig neu bauen.':
        'The mask of the nine letters, in alphabetical order and computed at six times the size. The typeface can be rebuilt completely from it.',
    'Schritt 3':
        'Step 3',
    'Von Pixeln zu Kurven':
        'From pixels to curves',
    '<b>potrace</b> legt Kurven um jede Form der Maske.':
        '<b>potrace</b> fits curves around every shape of the mask.',
    'Maßstab: Das n soll so hoch sein wie das n der Grundschrift. Das ergibt 3,10 Schrifteinheiten je Pixel der Maske.':
        'Scale: the n is to be as high as the n of the base font. That gives 3.10 font units per pixel of the mask.',
    'Die Kurven werden für TrueType in quadratische Kurven umgerechnet.':
        'For TrueType the curves are converted to quadratic curves.',
    'Jeder Buchstabe bekommt links und rechts 45 Einheiten Abstand.':
        'Every letter gets 45 units of space on the left and right.',
    'Breite vorher':
        'Old width',
    'Grundlage: UnifrakturMaguntia':
        'Base: UnifrakturMaguntia',
    'Peitzer Fraktur: neun Buchstaben nachgezeichnet':
        'Peitzer Fraktur: nine letters redrawn',
    '<span style="color:var(--gold2)">■</span> UnifrakturMaguntia &nbsp;&nbsp; <span style="color:var(--red)">▢</span> Peitzer Fraktur, auf gleiche Höhe des n gebracht':
        '<span style="color:var(--gold2)">■</span> UnifrakturMaguntia &nbsp;&nbsp; <span style="color:var(--red)">▢</span> Peitzer Fraktur, scaled to the same height of the n',
    'Schritt 4':
        'Step 4',
    'Einbau in die Grundschrift':
        'Integration into the base font',
    'Die neun Buchstaben ersetzen ihre Vorgänger in UnifrakturMaguntia. Alle anderen der 270 Zeichen bleiben.':
        'The nine letters replace their predecessors in UnifrakturMaguntia. All the other 270 glyphs stay.',
    '<b>Ligaturen:</b> 38 von 65 Regeln enthielten einen der neun Buchstaben, etwa ch, ck, tz und fi. Sie wurden entfernt, sonst wäre dort die alte Form erschienen.':
        '<b>Ligatures:</b> 38 of 65 rules contained one of the nine letters, for example ch, ck, tz and fi. They were removed, otherwise the old shape would have appeared there.',
    '<b>Umlaut:</b> Das ü ist aus dem neuen u und den alten Punkten neu zusammengesetzt.':
        '<b>Umlaut:</b> The ü is rebuilt from the new u and the old dots.',
    '<b>Name:</b> Die Lizenz reserviert den Namen UnifrakturMaguntia. Die Abwandlung heißt deshalb Peitzer Fraktur.':
        '<b>Name:</b> The licence reserves the name UnifrakturMaguntia. The derivative is therefore called Peitzer Fraktur.',
    'Stand 2.1: Einzelbuchstaben statt Ligaturen, neues ü':
        'As of 2.1: single letters instead of ligatures, new ü',
    'Mischsatz aus neuen und übernommenen Zeichen':
        'Mixed setting of new and inherited glyphs',
    'Zeichensatz (Auswahl)':
        'Character set (selection)',
    'Strichstärken':
        'Stroke weights',
    'Umriss 20 Einheiten nach innen':
        'Outline moved 20 units inwards',
    'Ausgangspunkt':
        'Starting point',
    'Umriss 20 Einheiten nach außen':
        'Outline moved 20 units outwards',
    'Schritt 5':
        'Step 5',
    'Sieben Schnitte, sechs davon berechnet':
        'Seven styles, six of them computed',
    'Wie er entsteht':
        'How it is made',
    'Im Schriftmenü':
        'In the font menu',
    'übernommene Zeichen 6 Einheiten je Seite kräftiger, passend zu den neuen':
        'inherited glyphs 6 units heavier per side, matching the new ones',
    'Umriss 20 Einheiten je Seite nach außen':
        'outline moved 20 units per side outwards',
    'Peitzer Fraktur, Fett':
        'Peitzer Fraktur, Bold',
    'um 10 Grad schräggestellt, Fraktur kennt keine echte Kursive':
        'slanted by 10 degrees; Fraktur has no true italic',
    'Peitzer Fraktur, Kursiv':
        'Peitzer Fraktur, Italic',
    'Bold, schräggestellt':
        'Bold, slanted',
    'Peitzer Fraktur, Fett und Kursiv':
        'Peitzer Fraktur, Bold and Italic',
    'Umriss 20 Einheiten nach innen, bei 9 Zeichen weniger':
        'outline moved 20 units inwards, less for 9 glyphs',
    'Ring um den Umriss: 12 Einheiten außen, 26 innen':
        'ring around the outline: 12 units outside, 26 inside',
    'Kleinbuchstaben zeigen auf die Großbuchstaben':
        'lowercase letters point to the capitals',
    'Gerechnet mit skia-pathops. Eine Einheit ist 1/2048 der Schriftgröße.':
        'Computed with skia-pathops. One unit is 1/2048 of the font size.',
    'Die Familie':
        'The family',
    'Zweifarbig setzen':
        'Two-colour setting',
    'Beide Lagen':
        'Both layers',
    'Lehre aus PowerPoint':
        'A lesson from PowerPoint',
    'Oben verankert: Schrift rutscht in die nächste Zeile':
        'Anchored at the top: the type slips into the next line',
    'Unten verankert: Vorschau nur 2 Punkt daneben':
        'Anchored at the bottom: preview only 2 points off',
    'Was schiefging':
        'What went wrong',
    'Vier Fehler und ihre Korrektur':
        'Four errors and their fixes',
    '<b>Schwarze Kästen.</b> Die erste Schrift zeigte jedes neue Zeichen als gefülltes Rechteck mit weißem Buchstaben. Die Nachzeichen-Bibliothek erwartete die Maske umgekehrt. Ein Zeichen im Code, <code>~</code>, behob es.':
        '<b>Black boxes.</b> The first font showed every new glyph as a filled rectangle with a white letter. The tracing library expected the mask inverted. One character in the code, <code>~</code>, fixed it.',
    '<b>Ersatzschrift.</b> PowerPoint zeigte nach dem Installieren eine serifenlose Schrift. Es liest die Schriftliste nur beim Start.':
        '<b>Fallback font.</b> After installation PowerPoint showed a sans-serif font. It reads the font list only at start-up.',
    '<b>Zu tief.</b> Die Überschrift ragte in die Zeile darunter. Am oberen Rand verankert, setzt PowerPoint die Zeile tiefer als berechnet. Unten verankert sank die Abweichung in der Vorschau von 8 auf 2 Punkt.':
        '<b>Too low.</b> The heading reached into the line below. Anchored at the top edge, PowerPoint places the line lower than calculated. Anchored at the bottom, the deviation in the preview dropped from 8 to 2 points.',
    '<b>Knötchen im Light.</b> Die erste Fassung schützte Haarstriche mit einem Umweg und erzeugte kleine Verdickungen. Version 2.1 trägt einfach gleichmäßig ab.':
        '<b>Lumps in Light.</b> The first version protected hairlines by a detour and produced small thickenings. Version 2.1 simply removes weight evenly.',
    'In Gebrauch':
        'In use',
    'Beispiel · Einladung':
        'Example · invitation',
    'Beispiel · Speisekarte':
        'Example · menu',
    'Beispiel · Urkunde':
        'Example · certificate',
    'Beispiel · Etikett':
        'Example · label',
    'Mitnehmen':
        'To take away',
    'Download und Lizenz':
        'Download and licence',
    'Alle sieben Schnitte als TTF und WOFF2, die Bauskripte, die Maske der neun Buchstaben und diese Unterlagen liegen auf GitHub.':
        'All seven styles as TTF and WOFF2, the build scripts, the mask of the nine letters and these documents are on GitHub.',
    'Die Schrift steht unter der <b>SIL Open Font License 1.1</b>. Sie darf frei genutzt, verändert und weitergegeben werden, auch gewerblich. Einzeln verkauft werden darf sie nicht.':
        'The typeface is released under the <b>SIL Open Font License 1.1</b>. It may be used, modified and redistributed freely, also commercially. It may not be sold on its own.',
    'Grundlage: UnifrakturMaguntia von j. „mach“ wust, nach der Mainzer Fraktur von Peter Wiegel.':
        'Base: UnifrakturMaguntia by j. “mach” wust, after Mainzer Fraktur by Peter Wiegel.',
    'Matthias Nattke und Uwe Ackermann, gebaut zusammen mit Claude':
        'Matthias Nattke and Uwe Ackermann, built together with Claude',
}

SEG.update({
    '9 Version 2.2: drei Peitzer Eigenheiten':
        '9 Version 2.2: three local features',
    'Am 16. Dezember 2026 kamen drei Ergänzungen dazu, die mit dem Ort zu tun haben. Jeder Schnitt hat seitdem 288 Zeichen; die vorhandenen Zeichen blieben unverändert. Die Abschnitte 1 bis 8 beschreiben den Weg bis Version 2.1.':
        'On 16 December 2026 three additions were made that have to do with the place. Every style has had 288 glyphs since then; the existing glyphs remained unchanged. Sections 1 to 8 describe the process up to version 2.1.',
    '<b>Niedersorbische Buchstaben.</b> č, ć, ě, ł, ń, ŕ, ś und ź, klein und groß. Die Akzente stammen aus vorhandenen Zeichen der Grundschrift und sitzen über den neuen Grundformen; ł und Ł haben einen Schrägstrich durch den Stamm. Damit lassen sich Namen wie Picnjo, Chóśebuz und Błota setzen.':
        '<b>Lower Sorbian letters.</b> č, ć, ě, ł, ń, ŕ, ś and ź, lowercase and capital. The accents come from existing glyphs of the base font and sit above the new base shapes; ł and Ł have a diagonal stroke through the stem. Names such as Picnjo, Chóśebuz and Błota can now be set. Lower Sorbian is the Slavic language of the region around Peitz and Cottbus.',
    '<b>Ligaturen.</b> ch, ck und tz sind aus den neuen Einzelformen zusammengesetzt: Der zweite Buchstabe rückt heran, bis sich die Formen leicht überlappen. Die Regeln sind wieder eingetragen, ſch folgt mit.':
        '<b>Ligatures.</b> ch, ck and tz are composed from the new single shapes: the second letter moves closer until the shapes overlap slightly. The rules have been entered again, and ſch follows along.',
    '<b>Zierstücke.</b> Ein Karpfen (U+E000) und der Peitzer Festungsturm (U+E001), beide vereinfacht aus Grundformen gezeichnet, der Turm nach einem Foto.':
        '<b>Ornaments.</b> A carp (U+E000) and the Peitz fortress tower (U+E001), both drawn in simplified form from basic shapes, the tower after a photograph.',
    'Abbildung 9: Die drei Ergänzungen der Version 2.2.':
        'Figure 9: The three additions of version 2.2.',
    '<b>Grenzen der Ergänzungen:</b> Die sorbischen Buchstaben hat kein Muttersprachler geprüft, der Strich im Ł ist knapp. Die Ligaturen sind zusammengeschoben, nicht gezeichnet. Im Schnitt Italic stehen die Zierstücke schräg.':
        '<b>Limits of the additions:</b> No native speaker has checked the Sorbian letters, and the stroke of the Ł is rather short. The ligatures are pushed together, not drawn. In the Italic style the ornaments are slanted.',

    'Neu in Version 2.2': 'New in version 2.2',
    'Niedersorbisch': 'Lower Sorbian',
    'Ligaturen': 'Ligatures',
    'Zierstücke': 'Ornaments',
    'Sechzehn Buchstaben für Ortsnamen und Texte der Region': 'Sixteen letters for place names and texts of the region',
    'Aus den neuen Formen zusammengesetzt, ersetzen sich beim Schreiben von selbst': 'Composed from the new shapes, substituted automatically while typing',
    'Karpfen und Peitzer Festungsturm, vereinfacht, auf U+E000 und U+E001': 'Carp and the Peitz fortress tower, simplified, at U+E000 and U+E001',
})

ROH = [
    ('Eine freie Frakturschrift in sieben Schnitten', 'A free blackletter typeface in seven styles'),
    ('Neun Buchstaben nach einem Schriftzug gezeichnet, der Rest aus UnifrakturMaguntia',
     'Nine letters drawn from a piece of lettering, the rest from UnifrakturMaguntia'),
    ('288 Zeichen · SIL Open Font License 1.1 · Dezember 2026', '288 glyphs · SIL Open Font License 1.1 · December 2026'),
    ('Drei Peitzer Eigenheiten', 'Three local features'),
    ('Vom Bild zur Schriftfamilie', 'From image to type family'),
    ('Drei Gewichte aus einem Umriss', 'Three weights from one outline'),
    ('Stammbreite des n in Schrifteinheiten (2048 je Geviert)', 'Stem width of the n in font units (2048 per em)'),
    ('Gold dahinter, Kontur darüber', 'Gold behind, Kontur on top'),
    ('Kontur und Regular haben dieselben Buchstabenbreiten. Zwei gleiche Textfelder übereinander ergeben die zweifarbige Schrift. In einer Lage geht es mit Goldfüllung und Textkontur.',
     'Kontur and Regular have the same letter widths. Two identical text boxes on top of each other give the two-colour type. In a single layer it works with a gold fill and a text outline.'),
    ('Neu gezeichnet und übernommen', 'Redrawn and inherited'),
    ('>Rot:</span> nach dem Schriftzug gezeichnet (das ü aus dem neuen u). Schwarz: aus UnifrakturMaguntia, in der Strichstärke angeglichen.',
     '>Red:</span> drawn from the lettering (the ü built from the new u). Black: from UnifrakturMaguntia, adjusted in stroke weight.'),
    ('An der Unterkante verankern', 'Anchor at the bottom edge'),
    ('>nächste Zeile<', '>next line<'),
    ('PowerPoint setzt die Zeile tiefer, als die Maße der Schriftdatei erwarten lassen. Hängt das Textfeld an seiner Unterkante, wirkt sich der zusätzliche Raum darüber kaum noch aus.',
     'PowerPoint places the line lower than the metrics of the font file suggest. If the text box hangs from its bottom edge, the extra space above hardly matters any more.'),
    ('Der Weg der Entstehung', 'How it was made'),
    ('<html lang="de">', '<html lang="en">'),
]

# ---------------------------------------------------------------- Version 2.3
SEG.update({
    'Bericht · Version 2.3 · 18. Dezember 2026': 'Report · version 2.3 · 18 December 2026',
    'Wie aus neun Buchstaben eines Bildes eine freie Schriftfamilie in acht Schnitten wurde.':
        'How nine letters from an image became a free type family in eight styles.',
    'Acht Schnitte: Light, Regular, Bold, Italic, Bold Italic, Kontur, Versal und Text, mit je 288 Zeichen (bis Version 2.1 waren es 270).':
        'Eight styles: Light, Regular, Bold, Italic, Bold Italic, Kontur, Versal and Text, with 288 glyphs each (270 up to version 2.1).',
    'Regular enthält die nachgezeichneten Formen. Alle anderen Schnitte sind daraus berechnet; im Schnitt Text sind zudem 30 Buchstaben neu konstruiert.':
        'Regular holds the traced shapes. All other styles are computed from it; in the Text style 30 letters are newly constructed as well.',
    'Abbildung 6: Die Familie, hier schon mit dem Schnitt Text aus Version 2.3.':
        'Figure 6: The family, shown here with the Text style from version 2.3.',
    'Alle acht Schnitte als TTF und WOFF2, die Bauskripte, die Maske der neun Buchstaben und diese Unterlagen liegen auf GitHub.':
        'All eight styles as TTF and WOFF2, the build scripts, the mask of the nine letters and these documents are on GitHub.',
    '10 Version 2.3: der Lese-Schnitt Text': '10 Version 2.3: the reading style Text',
    'Am 18. Dezember 2026 kam ein achter Schnitt dazu. Er ist für kleine Größen am Bildschirm gedacht, etwa Vorspann, Zitate und Bildunterschriften, und entsteht aus dem Schnitt Regular. Die sieben anderen Schnitte blieben unverändert.':
        'On 18 December 2026 an eighth style was added. It is meant for small sizes on screen, such as standfirsts, quotations and captions, and is built from the Regular style. The seven other styles stayed unchanged.',
    '<b>Kontrast und Laufweite.</b> Die Stämme sind um 22 Einheiten je Seite schmaler; der Stamm des n misst rund 168 statt 212 Einheiten. Haarstriche behalten ihre Stärke: Teile, die dünner als 70 Einheiten sind, bleiben ganz erhalten, Teile bis 120 Einheiten verlieren die Hälfte. Jedes Zeichen hat 22 Einheiten mehr Abstand.':
        '<b>Contrast and spacing.</b> Stems are 22 units per side thinner; the stem of the n measures about 168 instead of 212 units. Hairlines keep their weight: parts thinner than 70 units are fully preserved, parts up to 120 units lose half. Every glyph has 22 units of extra spacing.',
    '<b>Neue Buchstaben.</b> Die Großbuchstaben A bis Z und die Kleinbuchstaben k, x, y und z sind neu konstruiert: Eine simulierte Breitfeder, 35 Grad schräg gehalten, fährt Linienzüge ab. Bögen sind geknickt statt rund. 41 Akzentbuchstaben übernehmen den Akzent der alten Zeichnung.':
        '<b>New letters.</b> The capitals A to Z and the lowercase k, x, y and z are newly constructed: a simulated broad-nib pen, held at 35 degrees, follows stroke paths. Curves are broken instead of round. 41 accented letters reuse the accent of the old drawing.',
    '<b>Unterschneidung.</b> Für 580 Buchstabenpaare ist der Abstand aus den Umrissen gemessen und verringert.':
        '<b>Kerning.</b> For 580 letter pairs the gap was measured from the outlines and reduced.',
    'Abbildung 10: Der Schnitt Text neben dem Schnitt Regular in drei Größen.':
        'Figure 10: The Text style next to Regular in three sizes.',
    '<b>Grenzen des Schnitts Text:</b> Die Großbuchstaben sind eher eine gebrochene Antiqua als Fraktur. Die Formen sind berechnet und nicht von Hand ausgeglichen. ck und tz stehen nebeneinander statt als Ligatur. Bei acht Zeichen griff eine einfachere Ersatzrechnung. Geprüft wurde der Schnitt nur im Browser.':
        '<b>Limits of the Text style:</b> The capitals are closer to a broken roman than to Fraktur. The shapes are computed and not balanced by hand. ck and tz stand side by side instead of forming ligatures. For eight glyphs a simpler fallback calculation was used. The style was checked only in a browser.',
    '11 Dateien und Lizenz': '11 Files and license',
    'Acht Schnitte als TTF und WOFF2': 'Eight styles as TTF and WOFF2',
    'Fünf Schritte: Maske aus Bild, Nachzeichnen, Familie bauen, Webfonts, Schnitt Text':
        'Five steps: mask from image, tracing, building the family, web fonts, Text style',
})
ROH.append(('Eine freie Frakturschrift in acht Schnitten', 'A free blackletter typeface in eight styles'))
