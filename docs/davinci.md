# Serie DaVinci

DA01 erscheint als DAVINCI-Serie auf der Website. DA02, DA03 und DA04 sind über das Register eingetragen (`design_sheets.DAVINCI`,
Tests `test_series_sheet`). Blatt und Website mit DA02–DA04 sind noch nicht gebaut und gesichtet (offen, am Mac). Der Blattbau läuft mit
`python -m formgen.pipeline --series DaVinci`.


Eigene Serie neben BASIC und EXTENDED (Nutzerentscheid 27.11.2026): seltene, exklusive Spitzenmodelle der BASIC-Familie, je Modell mit
eigenem Signature-Skin. Reine Spiel-Assets für Cube Escape / KYBOS; „Funktion“ heißt Lesbarkeit im Spiel. Erstes Modell: **DaVinci-01
„Linea“**, Automatikgewehr, Blatt `DA01`, Skin **Sfumato** (0.52 „Atelier“, [Bericht](versions/0.52.md)); zweites Modell: **DaVinci-02
„Terzina“**, Impulsgewehr, Blatt `DA02`, Skin **Sanguigna** (0.79 „Triplet“, [Bericht](versions/0.79.md)); drittes Modell: **DaVinci-03
„Cannocchiale“**, Spähergewehr, Blatt `DA03`, Skin **Bronzo** (0.80 „Vantage“, [Bericht](versions/0.80.md)); viertes Modell:
**DaVinci-04 „Anello“**, Handkanone, Blatt `DA04`, Skin **Porpora** (0.81 „Signet“, [Bericht](versions/0.81.md)). Der Blattadapter
(`design_sheets.DesignSheet.author`) nummeriert die Typen auto_rifle 01, pulse_rifle 02, scout_rifle 03, hand_cannon 04.

## Register und Befehle

- Modelle unter `formgen/models/davinci/`, Register `formgen/davinci.py` (`MODELS`, `SHEETS`, `SKINS`). Blatt-ID `D<Linie><NN>`:
  Linie A = Grundform, NN = BALLON-Typ wie bei BA/EA (DA01 = Automatikgewehr, Klasse Langwaffe im Kanon). IDs sind ewig.
- Vokabular und Familienbausteine wie EXTENDED ([Modellsprache](modellsprache.md), [Design-Kanon](design-kanon.md)); nicht im
  EXTENDED-Register, nicht in den Linien EB–EN und nicht im Messblock des Kanons (der misst BASIC und EA).
- `~/Claude/cubeescape-nexogen/ce lock blender -- sh -c "cd $PWD && .venv/bin/python -m formgen.davinci preview d01 [--out <Ordner>] [--force]"` –
  Rastervorschau (CPU-Rasterizer, Sperre wie AGENTS.md › Befehle) aller Ansichten in Clay und im Skin, gleicher Maßstab,
  dazu ein Bogen `DA01_vorschau.png`. Ohne Blender, etwa 30 s; nur bei neuem Stempel `preview.json`, `--force` baut neu.
- `~/Claude/cubeescape-nexogen/ce lock blender -- sh -c "cd $PWD && .venv/bin/python -m formgen.davinci export d01"` – GLB, .blend und spec.json über
  BALLONs unverändertes `tools/blender_build.main` **ohne Ansichten** (kein Render). Der Wrapper setzt Farben und `finish` des Skins in
  `kit.MATERIALS` und benennt die Materialien `DA01_sfumato_<Rolle>`. Ziel `~/Library/Caches/CubeEscapeFormgen2/0.52/davinci/DA01/`;
  nur bei geändertem Stempel (`export.json`: Datensatz, Quellhash, Kit, Skinwerte, Wrapper), `--force` baut neu.
- Messzeile gegen die Familie: `formgen.kanon.measure_model(davinci.load("d01"), "DA01")` (etwa 90 s); Tests `tests/test_davinci.py`.

## DaVinci-01 „Linea“

### Auswahl unter drei Blockouts

Drei einfache Blockouts mit gleichem Griff, Magazin und Visier (Familienschnittstellen), Unterschiede nur in Silhouette, Hauptvolumen und
Linienführung; neutral (Clay) verglichen, gemessen mit `formgen.kanon` gegen BASIC A und EA01–EA17. Bilder und Quellen liegen außerhalb des
Repos (Bericht).

| | K1 Linea | K2 Arco | K3 Mandorla |
|---|---|---|---|
| Idee | gerade Oberlinie Kolben → Stirn, Daumenlochschaft, Nase steigt | Brückenbogen über dem Gehäuse trägt das Visier, freier Kühlmantel, Rahmenschaft | Gehäuse als Spitzoval (Linse), Balkenschaft |
| größte Seiten-IoU (G) | EA12/EA01 0,72 | EA01 0,74 | BA01/EA01 0,77 |
| Klarheit Achsen / Richtungen (G) | 0,51 / 0,82 | 0,57 / 0,81 | 0,40 / 0,78 |
| Eigenständigkeit | 4 | 3 | 4 |
| Zugehörigkeit zur Familie | 4 | 4 | 3 |
| Erkennbar als Automatikgewehr | 5 | 5 | 3 |
| Harmonie | 4 | 3 | 4 |
| Exklusive Wirkung | 5 | 3 | 4 |
| Summe | **22** | 18 | 18 |

K1 gewählt: Die gerade Linie über die ganze Länge ist sofort wiederzuerkennen, auch einfarbig und von weitem. Die Schaftschleife gibt den
Negativraum und erinnert an feine Sportwaffen. Es bleibt ein Gewehr der Familie (Griff, Schacht, Visier, mehrstufige Front). K2 wirkte wie ein
klassischer Tragegriff mit dünnem Rohr davor, K3 wie eine Gondel und am wenigsten wie ein Gewehr. Die Linse von K3 lebt als Schlossplatte
weiter. Die niedrige Klarheit von K1 lag an der frei gesetzten Unterlinie; im Ausbau gibt es nur noch einen Winkel (18°).

### Form

- **Linea (Leitmerkmal 1):** eine gerade Oberlinie u = 138 von der Schaftkappe bis zur Stirn, 806 mm, betont durch die Rückenleiste aus
  dunklem Titan und eine feine Goldlinie darunter. Darunter genau ein Schrägwinkel, 18°, gespiegelt um den Griff: Die Schaftstrebe steigt
  vom Griffboden nach hinten, die Nase des Vorderschafts nach vorn, das Unterteil hinten im selben Winkel. Alle übrigen langen Kanten sind
  waagerecht oder senkrecht (Test `test_linea`).
- **Vesica (Leitmerkmal 2):** Schlossplatte als Spitzoval (Schnitt zweier Kreise), 140 × 28 mm, auf beiden Gehäuseseiten als Intarsie ohne
  sichtbare Schrauben. Links sitzt der runde Energiekern (Oculus) als Schmuckstein über der vorderen Spitze: blanker Champagnerring, Glas,
  Leuchtring um eine dunkle Nabe. Er ist der eine Blickfang. Runde 1 hatte den Kern in der Mitte; Platte und Kern lasen sich dort als Auge.
- **Negativraum:** Der Daumenlochschaft ist eine geschlossene Schleife aus Kamm, Kolbenrücken und Strebe, die am Griffboden endet; der
  eingeschlossene Fläche misst rund 21 800 mm² (Test: > 8 000).
- **Hierarchie 60/30/10:** große Körper (Schale mit Schaft, Fahrgestell), mittlere (Schlossplatten, Nasenkappe, Rückenleiste, Magazin,
  Schaftkappe), kleine (Kern, Bedienteile, Riemenaufnahmen, Schrauben, Goldlinie, Schrift). Ruhige Flächen: Vorderschaftflanken und die Schale
  vor dem Kern bleiben frei.
- **Querschnitte:** Schulterfasen 7 × 10 mm an Schale und Schaft über die ganze Länge, Kielfasen an Unterteil und Vorderschaft, Draufsicht-
  Verjüngung der Front 46 → 38 mm, Seitenmulde im Vorderschaft parallel zur Nase.
- **Netz:** 25 928 Dreiecke im Export (G, BALLON-Kit mit Fasen; Ziel 20 k, Grenze 50 k wie EA15 mit 30 436 begründet): Der runde
  Kompensator mit drei Ringnuten und Ports trägt allein rund 4 000, die Schrift 1 600. Runde 4 senkte von 29 712 durch 24 statt 40 Segmente
  an Kompensator und Krone und 16 an den Riemenaufnahmen.
- **Familie:** Laufachse 106 und Visierlinie 68,5 mm wie BASIC-01, Griff BGM-1, Magazin BMW-R vor dem Bügel, Holovisier H0 auf BRI-22,
  Kompensator BMZ-15, Schichtung 2,5 mm, Radien R_BODY/R_MID/R_SMALL/R_FINE, Fuge waagerecht, Budgets (1 Blickfang, 2 Leuchten,
  1 Grafikband, 1 Schrift, 3 Akzent-Bedienfunktionen).

Messzeile (G, `formgen.kanon`, Klasse Langwaffe): Länge 905, Höhe 266, Breite 53 mm, L/H 3,4, Füllgrad 0,46, Visierlinie 68,5, 56 Teile,
121 Formen, Rundkörper 0,23, Quader 0,07, 14 Materialrollen, 10 blanke Teile, Klarheit Achsen 0,77 / Richtungen 0,90; kein Wert außerhalb des
Bands. Nachbar EA01 mit Seiten-IoU 0,70, BA01 0,64 (Kanon-Maß; `extended.side_iou` gegen BA01: 0,71).

### Skin „Sfumato“

Benannt nach Leonardos weichem Übergang von Licht in Schatten: ein tiefes, fast schwarzes Petrol, aus dem helle Elfenbeinflächen und wenige
Champagnerkanten auftauchen. Farben nur in `skins.toml` (`[skins.sfumato]`, `formgen = true`, auch als Finish für EXTENDED wählbar).

| Rolle | Farbe | Oberfläche (`finish`) | trägt |
|---|---|---|---|
| shell | Nachtpetrol `#173D46` (Hauptfarbe, 61 % der Seite) | seidenmatt beschichtet, rauh 0,45 | Schale, Schaft, Magazin |
| graphite | Elfenbein `#E4D9C3` (Sekundär, 19 %, mit den Platten 22 %) | Keramik seidenmatt, rauh 0,45 | Unterteil, Vorderschaft, Wangenpolster |
| anodized | Elfenbein `#E4D9C3` | Keramik, rauh 0,38 | Schlossplatten, Abzugsbügel, Griffboden, Anzeigenrahmen |
| dark_metal / sight_anod | dunkles Titan `#3D4247` / `#2E3236` | Rolle (Metall 0,8 / 0,6) | Nasenkappe, Rückenleiste, Schaftverbindung, Kompensator, Visier |
| trim | gebürsteter Champagner `#CDB68C` | Metall 1,0, rauh 0,28, anisotrop | Kernring, Laufbuchse, Krone, Schachtlippe, Zwischenlage, Schrauben, Leistenkappe |
| decal | Champagner `#CDB68C` (Druck) | Rolle (matt, rauh 0,5) | Goldlinie, Schrift |
| accent | Champagnergold `#C9A05C` | Metall 0,6, rauh 0,35 | nur Bedienung: Feuerwahlhebel, Magazinhalter, Ladehebel |
| rubber | warmes Schwarz `#1E2124` | Rolle | Griff, Schaftkappe, Griffpolster |
| energy | Bernsteinweiß `#FFD7A0` | leuchtend | Oculus, Munitionsanzeige, Absehen |

- Verteilung folgt der Architektur: Petrol trägt die Linea als ein Körper von Kolben bis Nase, Elfenbein das Fahrgestell darunter (der
  Familien-Zweiton umgekehrt: dunkel über hell, die Fuge bleibt waagerecht) und die Schlossplatten. Champagner nur an Kanten und am Kern.
- Kontraste (G, `extended_lines.delta_e`): Petrol/Elfenbein ΔE 68, Leuchte/Petrol 79, Petrol/Gummi 16. Nächste Familienskins nach der
  Schalenfarbe: Eisgrau 11, Carbon 12, Nachtwache 12 (alle neutralgrau; Petrol ist der einzige farbige dunkle Ton).
- Kennzeichnung: Schrift „DAVINCI-01  ED.I“ rechts am Vorderschaft (Editionsmarke), Goldlinie als einziges Grafikband. Gebrauchsspuren
  `wear = 0.25` (gepflegtes Sammlerstück), kein Schmutz.
- Grenzen: am Raster gewählt, nicht am AAA-Licht abgenommen. AgX bleicht helle und warme Töne (LESSONS); vor einem AAA-Render das Petrol und
  das Champagner am Cycles-Bild prüfen. Der Raster kennt `finish` nicht (Rauheit wirkt erst im GLB und in Blender).

## DaVinci-02 „Terzina“

Impulsgewehr (BALLON-Typ 02, Salve aus drei Schüssen), Blatt `DA02`, Modul `formgen/models/davinci/d02_davinci.py`, Kurzname `d02`.

### Auswahl unter drei Formstudien

Drei grobe Formstudien mit gleichem Griff BGM-1, Magazin wie BASIC-02, Kastenvisier H4 und gleicher Laufachse, neutral (Clay) im gleichen
Maßstab von links, als schwarze Silhouette und schräg verglichen; DA01 daneben als Familienreferenz. Referenzen für die Lesbarkeit: BASIC-02,
EA02 „Cadence“ und Volt-02 Service (K02). Alle drei lesen sich über einen Dreierrhythmus (Leuchtbalken, Taktschlitze, Kassetten) als
Salvenwaffe; die Studien übernehmen ihn als Typmerkmal. Quellen und Bilder liegen außerhalb des Repos (Bericht).

| | S1 Terzina | S2 Ala | S3 Vitruvio |
|---|---|---|---|
| Idee | tiefe, ruhige Laufkassette unter der geraden Oberkante, drei runde Taktfenster, Daumenlochschleife | Flügel: ein 18°-Winkel spitzt die Front zur Klinge, voller Schaft mit drei gestaffelten Federschlitzen | Kreis und Quadrat: Gehäuseblock, Ringschaft als Tangente der Oberkante, freier Lauf mit drei Taktringen |
| Seiten-IoU (G) BA02 / EA02 / K02 / DA01 | 0,67 / 0,48 / 0,59 / 0,77 | 0,64 / 0,60 / 0,60 / 0,63 | 0,68 / 0,55 / 0,60 / 0,56 |

**Nutzerwahl 05.12.2026: S1 Terzina.** Sie bleibt am nächsten an Linea (gleiche Oberkante, gleicher Winkel, gleiche Schleife) und trägt die
größte zusammenhängende Farbfläche; die drei Fenster lesen sich auch im Inventarbild (160 px) und als Silhouette.

### Form

- **Kassette (Leitmerkmal 1):** Die Schale reicht als ein Teil vom Gehäuseende bis zur Nasenkappe und vor dem Unterteil bis u 34 hinunter;
  die Kassette ist 98 mm tief (Test ≥ 90) und bildet mit dem Schaft eine Farbfläche (64 % der Seite). Darüber die gerade Oberkante TOP = 132
  von der Schaftkappe bis zur Stirn mit Rückenleiste aus dunklem Titan und der einzigen Goldlinie 12 mm darunter.
- **Terzina (Leitmerkmal 2):** drei runde Taktfenster Ø 38 ganz durch die Kassette, f 222/290/358 (Abstand 68), Mitte u 64, 8 mm unter dem
  Lauf; Rahmen Ø 46 beidseitig in der Sekundärfarbe, auf der Mittelebene je ein Leuchtring (Salvenanzeige: je Salvenschuss einer, eine
  Leuchtfunktion), der 14,5 mm Radius frei lässt. Das Trio ist der eine Blickfang und ersetzt Vesica und Oculus von DA01.
- **Ein Winkel:** 18° wie DA01, gespiegelt um den Griff – die Nase der Kassette steigt ab f 372 nach vorn, die Schaftstrebe vom Griffboden nach
  hinten, das Unterteil hinten im selben Winkel. Alle übrigen langen Kanten waagerecht oder senkrecht (Test).
- **Negativraum:** Daumenlochschaft als geschlossene Schleife (20 352 mm²), dazu die drei offenen Fenster.
- **Querschnitte:** Schulterfasen 7 × 10 mm an Schale und Schaft, Kielfasen an Kassette, Unterteil und Griffleiste, Draufsicht-Verjüngung der
  Front 46 → 40 mm erst vor dem letzten Rahmen (die Rahmen bleiben plan).
- **Familie:** Laufachse 100 und Visierlinie 68,5 mm wie BASIC-02, Griff BGM-1, Magazinform wie BASIC-02 (BMW-R, 38 × 104, 4°), aber 8 mm
  weiter vorn als dort (f 80 läge 3 mm im Abzugsbügel), Kastenvisier H4 (Impuls-Standard) auf BRI-22, Kompensator BMZ-15, Budgets (1 Blickfang,
  2 Leuchten ohne Visier, 1 Grafikband, 1 Schrift, 3 Akzent-Bedienfunktionen).
- **Netz:** 29 196 Dreiecke im Export (G; DA01 25 928, Grenze 50 k). Die Fensterrundungen laufen mit 32 Segmenten (40 ergaben 30 816).

Messzeile (G, `formgen.kanon`, Klasse Langwaffe): Länge 845, Höhe 259, Breite 53 mm, L/H 3,3, Füllgrad 0,51, Visierlinie 68,5, 53 Teile,
125 Formen, Rundkörper 0,26, Quader 0,10, 14 Materialrollen, 9 blanke Teile, Klarheit Achsen 0,82 / Richtungen 0,93; kein Wert außerhalb des
Bands. Nachbar nach Kanon-Maß EA12 0,74; `extended.side_iou` gegen DA01 0,78, BA02 0,64.

### Skin „Sanguigna“

Benannt nach Leonardos Rötelzeichnungen: Rötel auf Papier. Farben nur in `skins.toml` (`[skins.sanguigna]`, `formgen = true`, auch als
Finish wählbar). Gewählt am Raster.

| Rolle | Farbe | Oberfläche (`finish`) | trägt |
|---|---|---|---|
| shell | Rötel `#6E2F25` (Hauptfarbe, 64 % der Seite) | seidenmatt beschichtet, rauh 0,45 | Schale mit Kassette, Schaft, Magazin |
| graphite | Papier `#E3D3B8` (Sekundär, 14 %, mit den Rahmen 19 %) | Keramik seidenmatt, rauh 0,45 | Unterteil, Griffleiste, Wangenpolster |
| anodized | Papier `#E3D3B8` | Keramik, rauh 0,38 | Fensterrahmen, Anzeigenrahmen |
| dark_metal / sight_anod | warmes Titan `#3A3431` / `#2F2B29` | Rolle | Nasenkappe, Rückenleiste, Schaftverbindung, Kompensator, Visier |
| trim | gebürstetes Roségold `#C79A72` | Metall 1,0, rauh 0,28 | Laufbuchse, Krone, Schachtlippe, Zwischenlage, Schrauben, Leistenkappe |
| decal | Blassgold `#D9B98E` (Druck) | Rolle | Goldlinie, Schrift |
| accent | Champagnergold `#C9A05C` | Metall 0,6, rauh 0,35 | nur Bedienung: Feuerwahlhebel, Magazinhalter, Ladehebel |
| rubber | warmes Schwarz `#1F1C1B` | Rolle | Griff, Schaftkappe, Griffpolster |
| energy | Warmweiß `#FFE2B8` | leuchtend | Salvenanzeige, Munitionsanzeige, Absehen |

- Kontraste (G, `extended_lines.delta_e`): Rötel/Papier ΔE 63, Leuchte/Rötel 68, Rötel/Gummi 36. Nächste Schalenfarben anderer Skins: Scrip 20,
  Switchyard 30, Wayfarer 33.
- Runde 2 hatte blanke Fensterrahmen: Roségold nahm 5,1 % der Seite (Grenze 5 %) und das Papier nur 12,9 %. Papierfarbene Rahmen und eine tiefere
  Griffleiste heben die Sekundärfarbe auf 19,5 % und stellen das Trio als Rötelzeichnung auf die Schale.
- Kennzeichnung: Schrift „DAVINCI-02  ED.I“ rechts auf der Kassette vor den Fenstern, Goldlinie als einziges Grafikband, `wear = 0.25`.
- Grenzen wie Sfumato: am Raster gewählt; AgX bleicht warme Töne und machte ein Lackrot lachsfarben (LESSONS). Vor einem AAA-Render das Rötel
  am Cycles-Bild prüfen.

## DaVinci-03 „Cannocchiale“

Spähergewehr (BALLON-Typ 03, Einzelschuss mit Zielfernrohr; `type_de` „Scout-Gewehr“ wie EA03 und die Swift-Blätter), Blatt `DA03`, Modul `formgen/models/davinci/d03_davinci.py`, Kurzname `d03`.

### Auswahl unter drei Formstudien

Drei grobe Formstudien teilen Griff BGM-1, das Magazin wie BASIC-03 (BMW-R, 36 × 72, 4°), das Zielfernrohr Z1 „Tropfen“ mit dem Sitz wie
EA03 und die Laufachse u 96. Verglichen wurden sie neutral (Clay) im gleichen Maßstab von links, als schwarze Silhouette, schräg und im
Inventarbild (160 px). DA01 und DA02 standen als Familienreferenz daneben. Quellen und Bilder liegen außerhalb des Repos (Bericht).

| | S1 Cannocchiale | S2 Bilancia | S3 Riga |
|---|---|---|---|
| Idee | Front tritt unter der geraden Oberkante wie ein Auszugsfernrohr in drei Stufen zurück, zwei blanke Auszugsringe, Nase 18° | Waage: ein offener Rahmen um den freien Lauf spiegelt die Daumenlochschleife, beide Fenster im 18°-Winkel | Lineal: Ober- und Unterkante gerade und parallel von der Ferse bis zur Nase, Daumenloch als Schlitz |
| Seiten-IoU (G) BA03 / EA03 / K03 / DA01 / DA02 | 0,64 / 0,65 / 0,61 / 0,76 / 0,74 | 0,57 / 0,57 / 0,54 / 0,63 / 0,67 | 0,68 / 0,71 / 0,63 / 0,62 / 0,58 |

Empfohlen war S2 Bilancia: Sie hat die kleinste Seiten-IoU gegen alle Nachbarn, und ihre zwei Schleifen lesen sich auch schwarz und bei
160 px. **Nutzerwahl 06.12.2026: S1 Cannocchiale.** Das Fernrohr als Bild für „Spähen“ lässt sich auch einfarbig erkennen, und die
Familie bleibt sichtbar: gerade Oberkante, ein Winkel und die Schleife. Die hohe IoU gegen DA01/DA02 stammt vom gemeinsamen Schaft. Darum
prüft der Ausbau die Front getrennt.

### Form

- **Cannocchiale (Leitmerkmal 1):** Vor dem Gehäuse schiebt sich die Front in drei Auszügen aus. Jeder Auszug ist schmaler (46/42/38 mm) und
  hat eine höhere Unterkante (u 48/66/82). Die Stufen messen 18 und 16 mm, das sind im 160-px-Inventarbild knapp 3 px. Die erste Stufe endet
  bei f 280, die zweite bei f 420, die Stirn liegt bei f 600. Jeder Auszug beginnt 6 mm im vorigen unter einem blanken Auszugsring
  (10 mm lang, Querschnitt des Auszugs 1 mm größer). Rückenleiste und Goldlinie laufen über alle Stufen. So bleibt die Oberkante TOP = 128
  von der Schaftkappe bis zur Stirn eine gerade Linie. Test: Breite je Stufe ≥ 3 mm kleiner, Unterkante ≥ 15 mm höher. Die Stufen sind in der
  Silhouette nachgemessen.
- **Obiettivo (Leitmerkmal 2, Blickfang):** Links auf dem ersten Auszug (f 210, u 86) sitzt eine Stufenlinse. Drei konzentrische Stufen
  (r 16/12/8) treten je weiter heraus: ein blanker Ring, ein Tubus in der Sekundärfarbe und innen die Fokusanzeige (eine Leuchtfunktion).
  Die Linse wiederholt das Fernrohr im Kleinen. Sie sitzt vorn auf dem Fernrohrteil, nicht am Gehäuse wie der Oculus von DA01.
- **Ein Winkel:** 18° wie DA01/DA02, gespiegelt um den Griff. Die Nase des dritten Auszugs steigt ab f 560 nach vorn (Kante 42 mm), die
  Schaftstrebe steigt vom Griffboden nach hinten, das Unterteil hinten im selben Winkel. Alle übrigen langen Kanten sind waagerecht oder
  senkrecht (Test).
- **Negativraum:** Der Daumenlochschaft ist eine geschlossene Schleife (19 599 mm²).
- **Querschnitte:** Schulterfasen 7 × 10 mm an der Schale, an allen Auszügen (am dritten 6 × 9 mm) und am Schaft. Kielfasen an den Auszügen,
  am Unterteil und an der Griffleiste. In der Draufsicht verjüngt sich die Front in den drei Stufen.
- **Familie:** Laufachse 96 wie BASIC-03 (Lauf r 7,5), Visierlinie 64 mm über dem Lauf. Zielfernrohr Z1 „Tropfen“ (Scout-Standard) mit dem
  Sitz wie EA03: Ringstirn f 74, Rohrsattel auf der Schiene f −54 … −20, Klemmfuß auf der Schiene f 40 … 78, beide Schienen BRI-22 in die
  Rückenleiste versenkt. Griff BGM-1, Magazin wie BASIC-03 (Schacht f 92, frei vom Abzugsbügel bei f 82,7), Kompensator BMZ-15. Budgets wie
  DA02 (1 Blickfang, 2 Leuchten ohne Visier, 1 Grafikband, 1 Schrift, 3 Akzent-Bedienfunktionen).
- **Netz:** 34 444 Dreiecke im Export (G; DA02 29 196, Grenze 50 k). Allein das Zielfernrohr Z1 (Schnittstelle) bringt rund 9 000 mit.

Messzeile (G, `formgen.kanon`, Klasse Langwaffe): Länge 997, Höhe 258, Breite 53 mm, L/H 3,9, Füllgrad 0,42, Visierlinie 64, 62 Teile,
90 Formen, Rundkörper 0,46, Quader 0,10, 14 Materialrollen, 11 blanke Teile, Klarheit Achsen 0,85 / Richtungen 0,95; kein Wert außerhalb des
Bands. Nächster Nachbar nach Kanon-Maß ist EA12 mit 0,68. `extended.side_iou` ergibt DA01 0,755, DA02 0,753, EA03 0,64, BA03 0,63. Nur die
Front vor f 140 gemessen: DA01 0,68, DA02 0,64. Der Schaft allein (hinter f −120): DA01 0,75, DA02 0,84.

### Skin „Bronzo“

Benannt nach der Bronze, Leonardos Werkstoff für den Gran Cavallo: dunkle Bronze mit hellgrüner Grünspan-Patina und blanken Messingringen
wie an einem alten Fernrohr. Farben stehen nur in `skins.toml` (`[skins.bronzo]`, `formgen = true`, auch als Finish wählbar). Der Skin
wurde am Raster gewählt.

| Rolle | Farbe | Oberfläche (`finish`) | trägt |
|---|---|---|---|
| shell | dunkle Bronze `#4D3B26` (Hauptfarbe, 66 % der Seite) | seidenmatt beschichtet, rauh 0,45 | Schale, drei Auszüge, Schaft |
| graphite | Patina `#8DB3A0` (Sekundär, 14 %, mit `anodized` 15 %) | seidenmatt, rauh 0,45 | Unterteil, Griffleiste, Magazin, Wangenpolster |
| anodized | Patina `#8DB3A0` | rauh 0,38 | Linsentubus, Schienen, Anzeigenrahmen |
| dark_metal / sight_anod | dunkle Bronze, fast schwarz, `#302A24` / `#2A2622` | Rolle | Rückenleiste, Schaftverbindung, Kompensator, Zielfernrohr |
| trim | blankes Messing `#D4AE6A` | Metall 1,0, rauh 0,28 | Auszugsringe, Linsenring, Leistenkappe, Schachtlippe, Zwischenlage, Mündungskrone, Schrauben |
| decal | Messing `#D4AE6A` (Druck) | Rolle | Goldlinie, Schrift |
| accent | Champagnergold `#C9A05C` (Serie) | Metall 0,6, rauh 0,35 | nur Bedienung: Feuerwahlhebel, Magazinhalter, Ladehebel |
| rubber | warmes Schwarz `#1D1B19` | Rolle | Griff, Schaftkappe, Griffpolster |
| energy | Grünspanweiß `#C8FFF0` | leuchtend | Fokusanzeige, Munitionsanzeige, Absehen |

- Kontraste (G, `extended_lines.delta_e`): Bronze/Patina ΔE 50, Leuchte/Bronze 76, Bronze/Gummi 22, Messing/Bronze 53. Die nächsten
  Schalenfarben anderer Skins sind Carbon 21, Nachtwache 21, Nacht 22 und Sanguigna 23. Gegen Sfumato: Schale 30, Sekundär 25. Gegen
  Sanguigna: Schale 23, Sekundär 26. Der Test verlangt je ≥ 20. Dunkle Blautöne (Silberstift auf blauem Papier) schieden aus, weil sie
  Kobalt zu nahe lagen (ΔE 2–10).
- In der Messung vor dem ersten Rendern (r0) trug das Magazin die Schalenfarbe, und die Sekundärfarbe lag bei 14,4 %. Mit dem Magazin in Patina und der Griffleiste 16,5 mm
  tief (wie DA02) sind es 15,3 % (Grenze 15 %).
- Kennzeichnung: Die Schrift „DAVINCI-03  ED.I“ steht rechts auf dem ersten Auszug. Die Goldlinie ist das einzige Grafikband,
  `wear = 0.25`.
- Grenzen wie bei Sfumato: am Raster gewählt. Vor einem AAA-Render die Bronze und die Patina am Cycles-Bild prüfen (AgX bleicht warme Töne).

## DaVinci-04 „Anello“

Handkanone (BALLON-Typ 04, Revolver mit Trommel, Double Action; `type_de` „Handfeuerwaffe“ wie BA04 und EA04), Blatt `DA04`, Modul
`formgen/models/davinci/d04_davinci.py`, Kurzname `d04`. Klasse Kompakt im Kanon.

### Auswahl unter drei Formstudien

Drei grobe Formstudien teilen Griff BGM-1, Trommel und Kran mit den Maßen von BASIC-04 (Achse u 57, r 22,5), die Laufachse u 71, die gerade
Oberkante u 96 mit Rückenleiste, Kimme und Korn K1 „Klammer“, den Winkel 18° und den Energiekern links. Verglichen wurden sie neutral (Clay)
im gleichen Maßstab von links (2200 px/m), als schwarze Silhouette, schräg und im Inventarbild (160 px); BASIC-04, EA04 „Sledge“ und Volt-04
Service (K04) standen als Referenz daneben, DA01–DA03 in einer Serienleiste. Quellen und Bilder liegen außerhalb des Repos (Bericht).

| | S1 Anello | S2 Tamburo | S3 Scalpello |
|---|---|---|---|
| Idee | Die Schleife der Serie als geschlossener Fingerring vom Griffboden zum Laufmantel, gerade Oberkante, Nase 18°, freie Trommel | große freie Trommel (r 26) in einem offenen Rahmen, der Lauf liegt frei im Fenster; Nase und Fensterecke 18° | Meißelblock mit paralleler Ober- und Unterkante, Schneide 18°, Bullauge über der verborgenen Trommel, Schlitz als Schleife |
| Seiten-IoU (G) BA04 / EA04 / K04 | 0,76 / 0,70 / 0,70 | 0,70 / 0,76 / 0,63 | 0,83 / 0,83 / 0,74 |
| Front-IoU vor f 80 (G) BA04 / EA04 / K04 | 0,69 / 0,51 / 0,61 | 0,47 / 0,51 / 0,37 | 0,70 / 0,64 / 0,58 |

Gegen DA01–DA03 liegen alle drei bei 0,21–0,25 (Gewehre). Empfohlen war S1 Anello: Die Schleife der Serie wird zur Form, der Ring ist auch
schwarz und bei 160 px zu lesen, und keine Handfeuerwaffe der Familie hat ihn. S2 war nach den Zahlen am eigenständigsten, las sich aber als
langer Kasten; S3 lag zu nah an BA04 und EA04. **Nutzerwahl 07.12.2026: S1 Anello.**

### Form

- **Anello (Leitmerkmal 1):** Ein geschlossener Ring (Stab 12 mm, Breite 24) läuft auf der Höhe der Griffkappe (u −79) waagerecht nach vorn
  bis f 160 und senkrecht hinauf in den Laufmantel; die untere Vorderecke ist 14 mm gefast. Die Öffnung misst rund 11 100 mm² (Test
  > 8 000). Ihre Innenkante hinten folgt der Vorderkante des Griffs BGM-1 (15°): Vor dem Griff liegt kein Ringmaterial, die Finger der
  Griffhand haben Platz (Test mit Gegenprobe). Mantel und Ring bilden eine Farbfläche.
- **Castone (Leitmerkmal 2, Blickfang):** Mitten auf dem Ringpfosten (f 154, u −14) sitzt wie der Kopf eines Siegelrings ein runder
  Siegelkopf (r 12,5, quer durch den Pfosten, Sekundärfarbe). Links trägt er eine blanke Fassung (r 10) mit Leuchtstein (r 6,8,
  Ladeanzeige, eine Leuchtfunktion). Kopf und Fassung sind größer als der halbe Pfosten und stehen vor. In der Ego-Ansicht liegt der Stein
  links unten im Bild. Runde 1 hatte den Kopf nur links; rechts stand dann ein halber Kreis über dem Pfosten.
- **Ein Winkel:** 18° wie DA01–DA03. Die Nase des Laufmantels steigt ab f 222 zur Stirn f 262 (Kante 42 mm). Alle übrigen langen
  Außenkanten an Mantel, Ring und Rahmen sind waagerecht oder senkrecht (Test).
- **Gerade Oberkante:** u 96 vom Hahn bis zur Stirn, darauf die dunkle Rückenleiste (bis u 98, trägt Kimme, Kammeranzeige und Korn) mit
  blanker Kappe; darunter die einzige Goldlinie vom Trommelfenster bis vor die Nase.
- **Negativraum:** der Ring und das Trommelfenster mit der freien Trommel.
- **Querschnitte:** Schulterfasen 5 × 7 mm am Laufmantel, Kielfasen an Mantel, Ring und Rahmen.
- **Familie:** Griff BGM-1, Trommel und Kran mit den Maßen von BASIC-04 und den Bewegungen von EA04 (Kran schwenkt links aus, Trommel
  dreht 60° je Schuss), Laufachse u 71 (Lauf r 7,5), Visier K1 „Klammer“ (Visierlinie 38 über der Laufachse wie EA04), Hahn, Trommelriegel,
  Ego-Griffe und Hülsenauswurf wie EA04. Budgets: 1 Blickfang, 2 Leuchten ohne Visier (Leuchtstein, Kammeranzeige), 1 Grafikband,
  1 Schrift, 2 Akzent-Bedienfunktionen in Champagnergold (Trommelriegel, Hahn).
- **Netz:** 16 138 Dreiecke im Export (G).

Messzeile (G, `formgen.kanon`, Klasse Kompakt): Länge 305, Höhe 190, Breite 45 mm, L/H 1,6, Visierlinie 38, 3 Akzente, 30 Teile, 45 Formen,
Rundkörper 0,38, Quader 0,29, 11 Materialrollen, 5 blanke Teile, Klarheit Achsen 0,84 / Richtungen 0,90; nächster Nachbar nach Kanon-Maß
BA04 mit 0,54. Außerhalb des Bands liegt nur der Füllgrad: 0,67 (Band 0,29–0,40). Der Kanon misst die Hülle ohne Booleans, die Öffnung
des Rings zählt dort als gefüllt; die Seitensilhouette mit Schnitten ergibt 0,47 (BA04 0,40, EA04 0,38). Der Rest über dem Band ist das
Konzept: Der Ring spannt das Rechteck unter dem Lauf auf. `extended.side_iou` ergibt BA04 0,78, K04 0,72, EA04 0,71, EA05 0,46,
EA06 0,43, DA01–DA03 0,24–0,25. Nur die Front vor der Trommel (f 80): BA04 0,67, EA04 0,50, K04 0,60.

### Skin „Porpora“

Benannt nach Leonardos Silberstiftzeichnungen auf farbig grundiertem Papier: Purpur als Grund, silbergraue Linien, Gold an Fassung und
Kanten – dazu passt der Siegelring. Farben stehen nur in `skins.toml` (`[skins.porpora]`, `formgen = true`, auch als Finish wählbar). Der
Skin wurde am Raster gewählt.

| Rolle | Farbe | Oberfläche (`finish`) | trägt |
|---|---|---|---|
| shell | Purpur `#4A2140` (Hauptfarbe, 65 % der Seite) | seidenmatt beschichtet, rauh 0,45 | Laufmantel, Ring |
| graphite | Silberstift `#9198A0` (Sekundär, 9 %, mit `anodized` 18 %) | seidenmatt, rauh 0,45 | Rahmen |
| anodized | Silberstift `#9198A0` | rauh 0,38 | Trommel, Siegelkopf, Abzugsbügel, Griffboden, Anzeigenrahmen |
| dark_metal / sight_anod | dunkles Titan `#2E282C` / `#2A2428` | Rolle | Rückenleiste, Kran, Visier |
| trim | blankes Gold `#D6B46A` | Metall 1,0, rauh 0,28 | Steinfassung, Mündungsring, Leistenkappe, Schrauben |
| decal | Gold `#D6B46A` (Druck) | Rolle | Goldlinie, Schrift |
| accent | Champagnergold `#C9A05C` (Serie) | Metall 0,6, rauh 0,35 | nur Bedienung: Trommelriegel, Hahn |
| rubber | warmes Schwarz `#1E1A1D` | Rolle | Griff |
| energy | Rosenweiß `#FFD9F0` | leuchtend | Leuchtstein, Kammeranzeige, Visier |

- Kontraste (G, `extended_lines.delta_e`): Purpur/Silber ΔE 50, Leuchte/Purpur 71, Purpur/Gummi 26, Gold/Purpur 79. Die nächsten
  Schalenfarben anderer Skins sind Kobalt 24, Nacht 25, Carbon 26 und Eisgrau 26. Gegen Sfumato: Schale 35, Sekundär 30; gegen Sanguigna:
  32/31; gegen Bronzo: 34/20. Der Test verlangt je ≥ 20.
- In der Messung vor dem ersten Rendern (r0) war die Trommel dunkel (`dark_metal`), und die Sekundärfarbe lag bei 10,5 %. Mit der Trommel in
  Silber (`anodized`) sind es 17,6 % (Grenze 15 %); die silberne Trommel hebt zugleich das Typmerkmal der Handkanone hervor.
- Kennzeichnung: Die Schrift „DAVINCI-04  ED.I“ steht rechts auf dem Laufmantel vor dem Rahmen. Die Goldlinie ist das einzige Grafikband,
  `wear = 0.25`.
- Grenzen wie bei Sfumato: am Raster gewählt. Vor einem AAA-Render Purpur und Gold am Cycles-Bild prüfen (AgX bleicht warme Töne).

## Grenzen

- DA01 ist über Serienbau und Website verfügbar; DA02–DA04 stehen im Register, Blatt und Website sind am Mac zu bauen und zu sichten. Weitere
  Linien erfordern eine Auswahl.
- Der Kanon-Messblock misst nur BASIC und EA; DA01–DA04 stehen dort nicht, damit der Block für die Familie bleibt, wie er ist.
- Export ohne AAA-Bake und ohne Ansichten aus Blender; Prüfung der Form nur am Raster.
- `extended.side_mask` zeichnet Querzylinder als volle Scheiben und zählt Zylinderschnitte nicht als Durchbruch; die Taktfenster von DA02
  prüft deshalb ein eigener Geometrietest (`port_open`), die Seiten-IoU zählt die Fenster als gefüllt.
- Leuchtbudget: gezählt werden die Lichter der Waffe ohne die Visierbaugruppe; das Kastenvisier H4 bringt als Schnittstelle eigene
  Leuchten mit (DA02: Salvenanzeige und Munitionsanzeige = 2).
- Die Abdeckungsmaske des Rasters (`coverage_mask`) lässt eine Trommel mit Kammerschnitten aus (auch bei BA04). Schwarze Silhouetten für
  Vergleiche kommen darum aus `extended.side_mask`, derselben Maske wie die IoU (0.81).
