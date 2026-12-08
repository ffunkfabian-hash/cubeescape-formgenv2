# Serie DaVinci

DA01 erscheint als DAVINCI-Serie auf der Website. DA02 ist über das Register eingetragen (`design_sheets.DAVINCI`, Test
`test_series_sheet`); Blatt und Website mit DA02 sind noch nicht gebaut und gesichtet (offen, am Mac). Der Blattbau läuft mit
`python -m formgen.pipeline --series DaVinci`.


Eigene Serie neben BASIC und EXTENDED (Nutzerentscheid 27.11.2026): seltene, exklusive Spitzenmodelle der BASIC-Familie, je Modell mit
eigenem Signature-Skin. Reine Spiel-Assets für Cube Escape / KYBOS; „Funktion“ heißt Lesbarkeit im Spiel. Erstes Modell: **DaVinci-01
„Linea“**, Automatikgewehr, Blatt `DA01`, Skin **Sfumato** (0.52 „Atelier“, [Bericht](versions/0.52.md)); zweites Modell: **DaVinci-02
„Terzina“**, Impulsgewehr, Blatt `DA02`, Skin **Sanguigna** (0.79 „Triplet“, [Bericht](versions/0.79.md)).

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

## Grenzen

- DA01 ist über Serienbau und Website verfügbar; DA02 steht im Register, Blatt und Website sind am Mac zu bauen und zu sichten. Weitere
  Linien erfordern eine Auswahl.
- Der Kanon-Messblock misst nur BASIC und EA; DA01 und DA02 stehen dort nicht, damit der Block für die Familie bleibt, wie er ist.
- Export ohne AAA-Bake und ohne Ansichten aus Blender; Prüfung der Form nur am Raster.
- `extended.side_mask` zeichnet Querzylinder als volle Scheiben und zählt Zylinderschnitte nicht als Durchbruch; die Taktfenster von DA02
  prüft deshalb ein eigener Geometrietest (`port_open`), die Seiten-IoU zählt die Fenster als gefüllt.
- Leuchtbudget: gezählt werden die Lichter der Waffe ohne die Visierbaugruppe; das Kastenvisier H4 bringt als Schnittstelle eigene
  Leuchten mit (DA02: Salvenanzeige und Munitionsanzeige = 2).
