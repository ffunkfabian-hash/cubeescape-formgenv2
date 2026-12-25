# Changelog

## Patch ci-lock — PR-Check mit festen Paketversionen

- Der PR-Check installiert `requirements-lock.txt` statt offener Mindestversionen; `manifold3d` 4.0.0 (ohne `FillRule`, anderer Statustext) hatte `main` am 25.12.2026 ohne Codeänderung rot gemacht.
- `requirements.txt` begrenzt `manifold3d` auf unter 4; der Umstieg auf 4 ist eine eigene Änderung.

## Patch windows-lauf — Pipeline läuft unter Windows

- Cache-Sperren nutzen unter Windows `msvcrt` statt `fcntl` und warten wie bisher, bis der Halter fertig ist.
- Pfade in Quellhashes, Specs und Manifest stehen auf jedem System mit `/`; auf Mac und Linux ändert sich kein Schlüssel.
- Tests für Sperre und Pfadprüfung; `./check` unter Windows grün (1026 Tests, 32 übersprungen).

## 0.81.0 Signet

- DaVinci-04 „Anello“ (`DA04`) ist das vierte Modell der Serie DaVinci und ihre erste Handkanone: Die Schleife der Serie wird zum geschlossenen Fingerring vom Griffboden zum Laufmantel, vorn trägt der Ring wie ein Siegelring eine Fassung mit Leuchtstein; gerade Oberkante, freie silberne Trommel. Es trägt den neuen Signature-Skin „Porpora“ (Silberstift auf Purpur). Ausgewählt aus drei Formstudien. [Versionsbericht](docs/versions/0.81.md), [DaVinci](docs/davinci.md#davinci-04-anello)

## 0.80.0 Vantage

- DaVinci-03 „Cannocchiale“ (`DA03`) ist das dritte Modell der Serie DaVinci: ein Spähergewehr, dessen Front wie ein Auszugsfernrohr in drei Stufen unter der geraden Oberkante zurücktritt, mit zwei blanken Auszugsringen, einer Stufenlinse als Blickfang und Daumenlochschleife. Es trägt den neuen Signature-Skin „Bronzo“ (Bronze mit Grünspan-Patina). Ausgewählt aus drei Formstudien. [Versionsbericht](docs/versions/0.80.md), [DaVinci](docs/davinci.md#davinci-03-cannocchiale)

## 0.79.0 Triplet

- DaVinci-02 „Terzina“ (`DA02`) ist das zweite Modell der Serie DaVinci: ein Impulsgewehr mit tiefer Laufkassette unter der geraden Oberkante, drei offenen Taktfenstern als Salvenanzeige und Daumenlochschleife. Es trägt den neuen Signature-Skin „Sanguigna“ (Rötel auf Papier). Ausgewählt aus drei Formstudien. [Versionsbericht](docs/versions/0.79.md), [DaVinci](docs/davinci.md#davinci-02-terzina)

## 0.78.0 Full Circle

- Die freigegebenen Studien der Typen 06–17 ergänzen das Swift-Familienregister um 144 Blätter. Jede der zwölf Familien ist jetzt vom Automatikgewehr bis zur Pennant-Glefe vertreten. [Versionsbericht](docs/versions/0.78.md)

## 0.77.0 Wick Light

- Die zwölf freigegebenen Wisp-Pistolen sind als Typ 05 im Familienregister verfügbar, einschließlich der geschlossenen Bügelverbindung von Wisp-Halo. [Versionsbericht](docs/versions/0.77.md)

## 0.76.0 Bell Metal

- Die zwölf Knell-Revolver vom Typ 04 ergänzen das Familienregister um die freigegebene Fassung mit kannelierter Trommel. [Versionsbericht](docs/versions/0.76.md)

## 0.75.0 Long Watch

- Die zwölf ausgewählten Bacon-Scout-Gewehre ergänzen die Swift- und Echo-Familien um Typ 03. Der Serienfilter `Bacon` baut ihre Registerblätter. [Versionsbericht](docs/versions/0.75.md)

## 0.74.0 Fine Seams

- Die [Seriennamen](docs/seriennamen.md) legen das Präfix für jeden der 17 BASIC-Typen fest. Die Scout-Gewehre tragen den Namen Bacon und übernehmen die zwölf Familiennamen von Swift und Echo.
- Echo-Parhelion (SM02) übernimmt die freigegebene Studie mit drei Kristallfeldern. Damit sind alle zwölf Echo-Impulsgewehre in ihrer ausgewählten Fassung registriert.
- Echo-Kestrel (SH02), Echo-Halo (SJ02) und Echo-Moonwake (SL02) übernehmen die freigegebenen Typ-02-Studien mit Federplatte, Schaftbogen und Lackfächer.
- Echo-Reed (SB02), Echo-Sundown (SC02) und Echo-Tollgate (SD02) übernehmen die freigegebenen Studien auf Basis von Cadence, Field und Patrol.
- Echo-Spindle (SA02) übernimmt die freigegebene Volt-Patrol-Studie mit gerundeter Spindelhaube und Doppelrippe.
- Swift-Scrip (SF01) erhält den freigegebenen Messingsaum zwischen Holzschale und Metalldeckel.
- Die freigegebenen Detailfassungen von Swift-Spindle, Swift-Reed, Swift-Sundown und Swift-Tollgate sind unter SA01 bis SD01 registriert. Hinzu kommen Kestrel (SH01), Halo (SJ01) und Moonwake (SL01). [Versionsbericht](docs/versions/0.74.md)

## 0.73.0 Close Fit

- Echo-Wayfarer (SE02) und Echo-Switchyard (SG02) übernehmen die angepassten Griffauflagen. Hinzu kommen Echo-Scrip (SF02) mit der langen Holzhaube und Echo-Rook (SK02) mit der dreiteiligen Front. [Versionsbericht](docs/versions/0.73.md)

## 0.72.0 Contour

- Swift-Wayfarer (SE01) erhält den abgesenkten Holzschaft, Swift-Switchyard (SG01) die versetzte Front und Swift-Rook (SK01) das offene Schaftfenster. [Versionsbericht](docs/versions/0.72.md)

## 0.71.0 Low Relief

- Die zwölf Swift-Automatikgewehre tragen die Rahmenvisiere ihrer Linie. Die Mehrfachansichten zeigen den Sitz auf dem Gehäuse und die Öffnung des Rahmens.
- Echo verwendet die sichtbaren Griff-, Bügel- und Abzugsprofile der Impulsgewehr-Vorbilder. Die vorn sitzenden Magazine folgen BASIC BA02, die hinteren EXTENDED EA02.

- Zwölf Swift-Automatikgewehre und elf Echo-Impulsgewehre erhalten modellierte Linienmotive. Echo-Parhelion dient als Referenz für die 24 Modelle. [Versionsbericht](docs/versions/0.71.md)

## 0.70.0 Aftershock

- Für alle zwölf Swift-Automatikgewehre gibt es eine Echo-Ausführung als Impulsgewehr. Alle zwölf haben eigens gezeichnete Körper, Fronten und Schäfte. Sechs Modelle übernehmen die gestreckte Gliederung von BASIC, sechs die kompakteren Deckflächen von EXTENDED. Offene Rahmenvisiere sind am Modell sichtbar und in der Galerie einzeln wählbar. [Versionsbericht](docs/versions/0.70.md)

## 0.69.0 Afterlight

- Moonwake (SL01) und Parhelion (SM01) ergänzen Swift um ein signalrotes Fächerrelief und eine Reihe gefalteter Kristallflächen. [Versionsbericht](docs/versions/0.69.md)

## 0.68.0 Sundial

- Swift erhält die Automatikgewehre Halo (SJ01) und Rook (SK01). Halo verbindet die Spindle-Front mit einer schlanken Handschale und einem gegabelten Schaft. Rook kombiniert die Switchyard-Front mit gestaffelten Seitenplatten. [Versionsbericht](docs/versions/0.68.md)

## 0.67.0 Swift

- Die acht ausgewählten Automatikgewehre Spindle, Reed, Sundown, Tollgate, Wayfarer, Scrip, Switchyard und Kestrel bilden die Swift-Serie SA01–SH01. Serienbau, Konzeptblätter und 3D-Ansicht verwenden die gewählten Außenformen und Farben. Die vier Holzmodelle tragen ihre Maserung auch im GLB. Der gemeinsame Katalog enthält Volt-12 bis Volt-17, ZERO und DaVinci. Alle aktiven Waffen sind zusammen mit `--all-weapons` baubar. [Versionsbericht](docs/versions/0.67.md)

## 0.66.0 Pennon

- Die vier gewählten Schwerter bilden die Serie Volt-16. Der Serienbau erstellt K16 bis N16.

## 0.65.0 Ridgeline

- Die vier gewählten Maschinengewehre bilden die Serie Volt-15. Der Serienbau erstellt K15 bis N15.

## 0.64.0 Headland

- Die vier gewählten Raketenwerfer bilden die Serie Volt-14. Der Serienbau erstellt K14 bis N14.

## 0.63.0 Crest

- Die vier gewählten Granatwerfer sind als Volt-13 registriert. Der Serienbau erstellt K13 bis N13.

## 0.62.0 Lucent

- Die vier gewählten Spurgewehre bilden die Serie Volt-12. Der Serienbau erstellt K12 bis N12.

## 0.61.0 Showcase — EXTENDED als Blätter und Serie auf der Website, Linie T gelöscht, ein Namensstandard

- EXTENDED EA01–EA17 und die Linien EB–EN (221 Blätter) laufen als Kit-Modelle durch `formgen.pipeline` (`formgen/models/weapons/extended_sheets.py`, Register `AUTHORED`); Form wie die Rasterskizze, Skin der Linie; Auswahl `--series EXTENDED` oder `--series EXTENDED-<Linie>`.
- Website: neue Serie „EXTENDED-Serie“ (Linien A Grundform bis N Salt Flat) in beiden Ansichten; hebt die Ausnahme von der Viewer-Regel vom 25.11.2026 auf (Nutzer-Ja 29.11.2026).
- Kit-Modell VA01 „Longspan“ nicht mehr auf der Website und im Release-Zip (`site.HIDDEN`); Modell, Test und ID bleiben.
- Linie T gelöscht (BT01–BT13 samt EXTENDED-18 Trestle): Modellmodule, Generator-Architektur `trestle`, 3D-Sonderfälle, Specs, Prompts, Golden und die Tests nur dieser Modelle; T im Register `retired = "0.61"` (Registerschema 3, Migration aus 2), Buchstabe und Name bleiben vergeben.
- Ein Namensstandard: BASIC-Serie, EXTENDED-Serie, VOLT-Serie, KIT-Serie; Linien überall „Buchstabe · Name“; Karten „Waffentyp · Linie“.

## 0.60.1 Patch website-kategorien

- Waffenseite nach fünf Kategorien und 17 Waffenarten (aufklappbar, Inhaltsleiste), Volt-Blätter stehen bei ihrer Waffenart.
- Zweite Ordnung „Nach Serie“ (BASIC-Linien, Volt-Serie, Kit-Modelle → Linien); Knöpfe für Ansicht, Kategorie und Serie, Linienfilter, Stand in der Adresse; jede Karte nur einmal im HTML.
- Volt-Linie aus dem Kennbuchstaben der Blatt-ID (K trägt keine `sheet.variant`); 3D blättert in der Reihenfolge der Seite.
- Volt-Karten und 3D-Titel heißen nach Waffentyp und Linie wie BASIC („Handfeuerwaffe · Service“ statt „Volt-04 Service“); der Blattname bleibt suchbar, Modelldaten unverändert.

## 0.60.0 Gantry — Linie T (0.24–0.40) als ein Block nach main

- Die 14 Versionen der Linie T (BT01–BT13, Blatt-Spec 4) kommen unverändert in einem Merge, ihre Einträge unten behalten die Nummer.
- Abgleich mit main: Pipeline-Quellhash in `extended.source`; Schnitt-Test aus 0.38 nur für Linien ohne eigene Architektur, mit Gegenprobe.
- Register der eigenständigen Kits (`AUTHORED`, `SERIES`) in `formgen/models/weapons/authored.py`: die Geometrie-Stufe hängt nicht mehr an Raster und Website.

## 0.59.0 Prism

- Die vier gewählten linearen Fusionsgewehre bilden die Serie Volt-11. Der Serienbau erstellt K11 bis N11.

## 0.58.0 Lumen

- Die gewählten Fusionsgewehre Service, Patrol, Ranger und Field bilden Volt-10. Der Serienbau erstellt K10 bis N10.

## 0.57.0 Ember

- Die vier gewählten Scharfschützengewehre der Serie Volt-09 sind über den Serienbau als K09 bis N09 verfügbar.

## 0.56.0 Halo

- Die vier ausgewählten Volt-08-Schrotflinten Service, Patrol, Ranger und Field sind als K08 bis N08 über den Serienbau verfügbar.

## 0.55.0 Flare

- Volt-07 umfasst die gewählten Bögen Service, Patrol, Ranger und Field. Die Blätter K07 bis N07 sind mit `python -m formgen.pipeline --series Volt-07` baubar.

## 0.54.0 Mica

- Die vier ausgewählten Maschinenpistolen sind als Volt-06 (K06 bis N06) mit `python -m formgen.pipeline --series Volt-06` baubar.

## 0.53.0 Beacon

- Die gewählten Pistolen Service, Patrol, Ranger und Field sind als Volt-05 (K05 bis N05) registriert und mit `python -m formgen.pipeline --series Volt-05` baubar.

## 0.52.1 Patch pin48

- Pin auf Agent Tools 0.48.0 (`b15e808`), Lader `ce` folgt; sonst keine Änderung.


## 0.52.0 Atelier — Serie DaVinci, DaVinci-01 „Linea“ mit Signature-Skin „Sfumato“

- Neu: eigene Serie DaVinci (Blatt `D<Linie><NN>`, Register `formgen/davinci.py`), erstes Modell DaVinci-01 „Linea“ (`DA01`, Automatikgewehr): gerade Oberlinie vom Kolben bis zur Stirn, Daumenlochschaft als geschlossene Schleife, ein einziger Schrägwinkel (18°), Vesica-Schlossplatte mit Oculus-Kern; aus drei Blockouts gewählt ([DaVinci](docs/davinci.md)).
- Neu: Skin „Sfumato“ – Nachtpetrol, Elfenbein, dunkles Titan, gebürsteter Champagner; mit `finish` (Rauheit/Metall je Rolle), auch als Finish für EXTENDED wählbar.
- Neu: `python -m formgen.davinci preview|export` – Rastervorschau Clay + Skin; GLB, .blend und spec.json über BALLONs Kit ohne Ansichten, Materialien `DA01_sfumato_<Rolle>`.
- Hinweis: Ein neuer Skin ändert den Hash von `skins.toml`; die Blätter der BASIC-Pipeline gelten beim nächsten Lauf als veraltet (wie 0.38).

## 0.51.0 Relay

- Die vier freigegebenen Handfeuerwaffen Service, Patrol, Ranger und Field bilden Volt-04 (K04 bis N04). Alle vier Modellblätter lassen sich mit `python -m formgen.pipeline --series Volt-04` bauen.

## 0.50.0 Survey

- Die freigegebenen Scout-Gewehre Service, Patrol, Ranger und Field bilden Volt-03 (K03 bis N03). Der gemeinsame Bau läuft über `python -m formgen.pipeline --series Volt-03`.

## 0.49.0 Cascade — ZERO-03 „Cascade“, Impulsgewehr der ZERO-Reihe

- Neu: [ZERO-03 „Cascade“](docs/zero.md#zero-03-cascade) (Blatt `ZA03`, `formgen/models/zero/z03_cascade.py`), Impulsgewehr mit Dreier-Salve, Nutzerwahl P1 „Staffel“ mit Daumenloch-Schaft S2a. Der Körper fällt in drei 45°-Stufen nach vorn ab und wird dabei schmaler; drei Leuchtnuten (Schaftfuge, zwei Stufenflächen) leuchten bei der Salve von hinten nach vorn. Der Schaft liegt bündig mit dem Deck. Seiten-IoU 0,70 gegen BA02, 0,59 gegen EA02, `kanon.outside` ohne Befund. Stilprüfung durch ein zweites Modell: Runde 2 Freigabe.

## 0.48.0 Pulse

- Volt-02 ist als Impulsgewehrserie mit Service (K02), Patrol (L02), Ranger (M02) und Field (N02) über `python -m formgen.pipeline --series Volt-02` baubar.

## 0.47.0 Volt

- Volt-01 umfasst Service (K01), Patrol (L01), Ranger (M01) und Field (N01). Die freigegebenen Kits lassen sich gemeinsam über `python -m formgen.pipeline --series Volt-01` bauen.

## 0.46.0 Zero — ZERO-01 „Crosshair“, neues Automatikgewehr der BASIC-Familie

- Neu: [ZERO-01 „Crosshair“](docs/zero.md) (Blatt `ZA01`, `formgen/models/zero/z01_crosshair.py`). Das Gehäuse ist ein offener Achteckrahmen, der Nullrahmen. Verschluss, Leuchtkammer, Zuführsäule und Steg bilden darin ein Fadenkreuz. Die Silhouette folgt Arm – Rahmen – Arm, mit L-Schaft (Keilbalken) und 45° als wiederkehrendem Winkel. Ausgewählt aus zehn Rasterskizzen; Seiten-IoU 0,77 gegen EA01, 0,75 gegen BA01, `kanon.outside` ohne Befund (Formen 173 über dem Bandmaximum 164, nur nach unten geprüft).
- Neu: [ZERO-02 „Facet“](docs/zero.md#zero-02-facet) (Blatt `ZA02`, `formgen/models/zero/z02_facet.py`), Nutzerwahl aus vier Formvarianten mit geschlossenem Gehäuse. Facettenkeil nach V1 Black Ice: Gehäuse, Haube und Schaft teilen einen Sechskant-Querschnitt, eine erhabene blanke Facettenleiste läuft als Leitlinie über die ganze Waffe und wird links zur Leuchtkante (Blickfang). Der Keilschaft steigt nach hinten und hat einen waagerechten Schlitz. Seiten-IoU 0,78 gegen EA01, 0,71 gegen BA01; im Paar mit ZA01 0,66 (genaues Maß, Grenze 0,70).
- Neu: ZERO-Reihe im selben Ladeweg wie EXTENDED (`extended.PACKAGES`, Blatt-ID `Z<Linie><NN>`); die EA-Quellhashes bleiben bytegleich.
- Behoben: `tools/extended_render.py` baute für ein Modell ohne Linienregister still EXTENDED-01 (Blatt-ID über das EXTENDED-Register); jetzt rendert es die eigene Grundform, Test mit Gegenprobe.

## 0.45.0 Longspan

- VA01 Longspan ist ein eigenständiges Automatikgewehr mit offener Längsbrücke. Der Bau über `python -m formgen.pipeline VA01` erzeugt das Rasterblatt und die lokale Vorschau aus dem v2-Kit. Die Kanonmessung bewertet auch die Richtungen langer Profilkanten.

## 0.42.2 Patch kanon-klarheit — Klarheit der Seitenkonturen im Design-Kanon

- Neu: Der Kanon misst die Klarheit der Seitenprofile (Anteil waagerechter/senkrechter Kanten, Anteil der sechs häufigsten Richtungen) mit Grenze je Klasse; `outside` meldet unruhige Konturen. Anlass: Astras HORIZON-Skizzen lagen alle darunter („klare Formen wie BASIC und EXTENDED … garnicht“).

## 0.42.1 Patch kanon-detail — Detaildichte im Design-Kanon

- Neu: Der Kanon misst je Modell die Detaildichte (Teile, Formen, Anteil Rundkörper und Quader, Materialrollen, blanke Kanten) mit Bändern je Klasse; `formgen.kanon zeile` und `outside` nennen Werte außerhalb des Bands. Anlass: Astras Formstudien wirkten blockig und lagen trotzdem in den Proportionsbändern.

## 0.42.0 Canon — Design-Kanon für eine weitere Waffen-Generation

- Neu: [Design-Kanon](docs/design-kanon.md) – Grundsätze, Silhouette und Proportion, Formvokabular, Motivtabelle EA01–EA17, Materialrollen und Skins, „Nie wieder“ aus allen Nutzerkorrekturen, die Tests dazu und der Ablauf für eine neue Generation; jede Aussage mit Fundstelle.
- Neu: `python -m formgen.kanon messen [--check]` misst die 34 Modelle (BASIC A und EA: Länge, Höhe, Breite, L/H, Füllgrad, Visierlinie, Akzente, Hände, Rollen, nächster Nachbar) und schreibt Tabelle und Bänder je Klasse in den Kanon; ein Test meldet, wenn er veraltet.
- Neu: `python -m formgen.kanon paket --out <Ordner>` bündelt Kanon, [Stilprüfung](docs/kanon-stilpruefung.md), Modellsprache, Register, Skins und acht Musterlösungen für eine fremde Entwurfssitzung.

## 0.40.0 Moraine

- BT13 erweitert Linie T um einen stilisierten Trommel-Granatwerfer mit facettiertem Mittelkörper, gerader Front und W1-Visier. [Versionsbericht](docs/versions/0.40.md)

## 0.39.0 Filament

- BT12 ergänzt Linie T um ein Spurgewehr mit offenem Leuchtring, geradem Lauf und H3-Reflexvisier von BASIC-12. [Versionsbericht](docs/versions/0.39.md)

## 0.38.1 Patch ext-magazin — Schrägmagazin und Signalrot nach der AAA-Abnahme

- Behoben: Mündungs- und Frontstreckung scherten das nach vorn hängende Schrägmagazin von EA06 (EF06: Körper trapezförmig, Bodenplatte abgelöst); ein Magazin, das hinter dem Schnitt einsteckt, bleibt im EXTENDED-Weg starr. Neu gebaut: ED06, EE06, EF06, EL06, die übrigen 200 Linienblätter bleiben gleich.
- Signalrot: metallische Schale `#B3140E` statt Lack `#B23A2E`; als Lack wurde jedes Rot im AgX-Licht lachsfarben ([EXTENDED](docs/extended.md)).

## 0.37.0 Plover

- BT11 ergänzt Linie T als lineares Fusionsgewehr mit offenem Heckrahmen, drei Keramiklamellen, geradem Lauf und dem Z2-Visier von BASIC-11. [Versionsbericht](docs/versions/0.37.md)

## 0.36.0 Calyx

- BT10 ergänzt die Linie T um ein Fusionsgewehr mit offenem Keramikkelch, sichtbarem Kern, gerader Front und F1-Visier aus BASIC-10. [Versionsbericht](docs/versions/0.36.md)

## 0.35.0 Avocet

- BT09 erweitert Linie T um ein Scharfschützengewehr mit offenem Sichelheck, gerader Front und dem vollständigen Z3-Zielfernrohr von BASIC-09. Bei der anschließenden Prüfung der gesamten Linie T erhielten BT03, BT05, BT06 und BT08 geradere Frontkonturen. [Versionsbericht](docs/versions/0.35.md)

## 0.34.0 Skiff

- BT08 ergänzt die Linie T als Schrotflinte mit eigenem Fensterheck, ansteigender Kufe und dem offenen K2 von BASIC-08. Ein Wechselmodul füllt die gesamte Ladung im animierten Viewer. Sechs einzeln modellierte Lichtzellen stehen in zwei Dreierreihen für sechs Schuss. [Versionsbericht](docs/versions/0.34.md)

## 0.33.0 Quill — Lark

- Lark ergänzt Linie T als Bogen BT07 mit 68,77 mm Gesamtbreite und dem B1-Pinvisier von BASIC-07. [Versionsbericht](docs/versions/0.33.md)

## 0.32.0 Windward — Tern

- Tern ergänzt Linie T als Maschinenpistole BT06 mit 47,00 mm Gesamtbreite und dem H2-Visier aus BASIC-06. [Versionsbericht](docs/versions/0.32.md)

## 0.31.0 Pinion — Swift

- Swift (BT05) erhält eine helle Federkontur, 33,50 mm Gesamtbreite und die offene Visierung von BASIC-05. [Versionsbericht](docs/versions/0.31.md)

## 0.30.0 Imprint — Ladesiegel

- Cairns linkes Medaillon trägt einen animierten Lichtring und das Prägezeichen. Der GLB-Clip und die abbrechbare Nachladevorschau im Viewer verwenden denselben Übergabezeitpunkt. [Versionsbericht](docs/versions/0.30.md)

## 0.29.0 Strata — Cairn

- Cairn (BT04) erhält eine geschichtete Außenform und die offene Visierung von BASIC-04. Die Gesamtbreite beträgt 44,83 mm. [Versionsbericht](docs/versions/0.29.md)

## 0.27.0 Plume — Heron

- Heron (BT03) erhält eine offene Heckwange, eine zweigeteilte Front und das vollständige Z1 „Tropfen“ von BA03. Die Breite über alle Teile beträgt 47,0 mm. [Versionsbericht](docs/versions/0.27.md)

## 0.26.0 Lamella — Vesper

- Vesper (BT02) erhält einen offenen Heckrahmen und drei getrennte Impulssegmente mit je einer eigenen Lichtmarke. Vesper übernimmt das vollständige H4 „Kasten“ von BASIC-02 samt Ring-Punkt-Absehen und drei Zielankern für Unity. Die Gesamtbreite beträgt wie bei BASIC-02 51,0 mm. [Versionsbericht](docs/versions/0.26.md)

- Die gebogenen Konturen des H4 und seines gezeichneten Absehens werden auf ein Nanometer gerundet. So lässt sich der Modellhash auf macOS und Linux exakt prüfen.

## 0.24.0 Crossbeam — TRESTLE im BASIC-Pass

- EXTENDED-18 auf Blatt BT01 mit H0, BASIC-Anbauteilen und eigenen Spielankern. BT02–BT05 behalten ihre Außenformen. [Versionsbericht](docs/versions/0.24.md)

## Patch agents-abschnitte — AGENTS.md im Standard

- `AGENTS.md` trägt die Standardabschnitte (Projekt, Wahrheit und Aktualität, Befehle, Regeln, Definition of Done); die Regeln sind nur umsortiert, ihr Wortlaut bleibt. `./ce lint` ohne Fehler; der Pin auf 0.46 (Warnung) kommt mit der nächsten Version, ein Pin verlangt die Patch-Nummer +1 und machte alle Blattcaches veraltet.

## 0.38.0 Foundry — EXTENDED-Linien, Finish und Rollentest

- Neu: 12 eigene Formlinien für alle 17 EXTENDED-Modelle (EB01 … EN17, 204 Waffen) im Register `data/extended_lines.toml`, gebaut mit den silhouettenerhaltenden Eingriffen des Generators (Strecken, Mündung, Magazin, Leuchtstreifen, Weglassen, Visier), ohne Verkleidung; jede Linie weicht nach dem BASIC-Maß sichtbar von ihrem EA ab.
- Neu: Finish – jeder Waffen-Skin frei auf jedes EXTENDED-Blatt, als Rastervorschau (`python -m formgen.extended_lines sketch|finishes`) und als AAA (`tools/extended_render.py --line/--finish`); acht neue Skins für die Linien.
- Neu: Rollentest (Flächenanteil je Rolle, ΔE der Hauptrollen und der Leuchtrolle); Nachtschicht und Frost fielen als Linienskin durch, C und L tragen Schiefer und Eisgrau.
- Behoben: geteilte Schnittkörper wurden beim Strecken doppelt verschoben (EXTENDED und BASIC-02, Patch basic-schnitte unten), die Frontstreckung riss an EA06 die Mündung ab ([EXTENDED](docs/extended.md), [Bericht](docs/versions/0.38.md)).

## Patch basic-schnitte — geteilte Schnittkörper im Generator (erschienen mit 0.38.0)

- `generator.adapt` kopiert jedes Teil einzeln: Der BALLON-Pilot BASIC-02 teilt den Laufkanal zwischen `pulse_chamber` und `handguard`, der Generator verschob ihn je Teil erneut (BB02 77 mm zu weit vorn, BC02/BE02/BG02 mit negativer Länge).
- Neu gebaut: Specs und Prompts von BB02, BC02, BD02, BE02, BG02, BJ02, BL02, BM02 (Golden nachgezogen); alle übrigen 196 Blätter bitgleich. Test `tests/test_generator_cuts.py` mit Gegenprobe ([Bericht](docs/versions/0.28.md)).

## Patch extended-familie — Abschluss der EXTENDED-Familie

- Motivtabelle aller 17 EXTENDED-Modelle und Ergebnis der Familienprüfung in `docs/auftrag-extended-familie.md`; der Satz „Keine Blatt-ID“ ist durch die Blatt-ID `EA<NN>` ersetzt.
- Lehre zu `mesh_plan` aus 0.28 korrigiert: beide Laufrichtungen schneiden gleich ([Nachtrag](docs/extended.md)).
- Urteil „Ergebnis“ für 0.17–0.28 nach Merge eingetragen (0.23 und 0.25 nachgebessert, mit je einer Lehre).

## 0.28.0 Quiver — EXTENDED-07 Kampfbogen und EXTENDED-12 Spurgewehr

- Neu: EXTENDED-07 „Caliper“ (`formgen/models/extended/e07_caliper.py`), ein Compound-Kampfbogen als Klammer: Ein tief eingezogener Bügel mit Keilrippe trägt vorn zwei Wurfarmtaschen, die Wurfarme laufen fast parallel nach hinten zu großen Rollen (Spanne 0,80 m statt der Sichel von BASIC-07). Pinvisier B1 über dem Pfeil auf einem Höhenschlitten, Spannlicht als Halbmond, Sehne mit Wicklungen lesbar.
- Neu: EXTENDED-12 „Shuttle“ (`formgen/models/extended/e12_shuttle.py`), ein Spurgewehr als Weberschiffchen: Der Einteilkörper ist eine Spindel mit Ovalquerschnitt, durch ihr Auge läuft die Strahlachse, darin leuchtet die Fokusspule; vorn tritt das freie Fokusrohr mit Kegel aus der Spitze, die Zelle ist der Bauch.
- Blatt-IDs `EA07`/`EA12` (nur ID); Tests `tests/test_extended_sonder.py`; `tools/extended_render.py` mit Nahaufnahmen für beide (additiv) ([EXTENDED](docs/extended.md), [Bericht](docs/versions/0.28.md)).

## 0.25.0 Pauldron — EXTENDED-09 Scharfschützengewehr und EXTENDED-14 Raketenwerfer

- Neu: EXTENDED-09 „Theodolite“ (`formgen/models/extended/e09_theodolite.py`), ein Repetier-Scharfschützengewehr als Messinstrument: Der Rautenrumpf mit Gürtel steht auf drei Stützen (Magazin, Pylon und Kolbenbein auf Gummisohlen) und spannt dazwischen frei. Der Kolben ist Teil des Rumpfs, Blickfang ist eine Libelle.
- Neu: EXTENDED-14 „Keelson“ (`formgen/models/extended/e14_keelson.py`), ein Raketenwerfer mit Rumpf: Das Startrohr liegt als Deck auf einem tiefen Kiel mit Tropfenquerschnitt, die Stirn ist ein Tropfen. Der Schultersattel ist ein kleiner Kiel, Blickfang ist eine Zielerfassungsraute; die Sicht am Seitenvisier W2 bleibt frei wie bei BASIC-14.
- Nach der Sichtung: E09 ohne dünne Stifte (Gummisohlen unter Pylon und Kolbenbein), E14 mit Visierkonsole aus Schale und Kiel und Klemmleisten.
- Blatt-IDs `EA09`/`EA14` (nur ID); Tests `tests/test_extended_schulter.py` mit genauem Seitenmaß für Querprofile ([EXTENDED](docs/extended.md), [Bericht](docs/versions/0.25.md)).

## 0.23.0 Breacher — EXTENDED-08 Schrotflinte und EXTENDED-13 Granatwerfer

- Neu: EXTENDED-08 „Brace“ (`formgen/models/extended/e08_brace.py`), eine Vorderschaftrepetierflinte mit zwei Läufen nebeneinander: Brillen-Querschnitt (zwei Wülste) in Gehäuse, Schiebemantel und Mündungsjoch, offener Brillenspalt zwischen den freien Läufen, Zwillingsauge als Blickfang; die Streuung liest sich als Breite statt als Trichter.
- Neu: EXTENDED-13 „Mantlet“ (`formgen/models/extended/e13_mantlet.py`), ein halbautomatischer Granatwerfer mit Panzerhaube: Helmwölbung über dem Verschluss mit Schirm über der Stirn, Visiergasse durch die Wölbung, Kastenmagazin vor dem Griff statt Trommel, Ladeanzeige in Geschossform.
- Runde 9/10 nach der Sichtung: Spaltkolben (E08) und Lamellenkolben (E13), geschichtete Flanken und Mantel, Schirm mit Materialstärke und Fase, Detaildichte wie die Piloten.
- Runde 12/13 nach der zweiten Sichtung: Brillenfenster im Kolben von E08, Kolbenschalen als Fortsetzung der Haube bei E13, eingezogene und gefaste Querschnitte der Hauptkörper.
- Blatt-IDs `EA08`/`EA13` (nur ID); Tests `tests/test_extended_streuung.py` ([EXTENDED](docs/extended.md), [Bericht](docs/versions/0.23.md)).

## 0.22.0 Torrent — EXTENDED-06 Maschinenpistole und EXTENDED-15 Maschinengewehr

- Neu: EXTENDED-06 „Wishbone“ (`formgen/models/extended/e06_wishbone.py`), eine kompakte Maschinenpistole als Gabelbein: Der Magazinschacht ist zugleich Vordergriff und steht 24° nach vorn gespreizt, der Griff 15° nach hinten; T-Querschnitt (Creme-Deck kragt über den Graphit-Rumpf), Kinnstirn parallel zum Schacht, dreieckiges Λ-Fenster als Blickfang.
- Neu: EXTENDED-15 „Flywheel“ (`formgen/models/extended/e15_flywheel.py`), ein Maschinengewehr mit großer Gurttrommel quer unter dem Gehäuse als Schwungrad (offene Nabe, fünf Speichen, eine davon leuchtet als Füllstand) und Kühlmantel mit Kreuz-Querschnitt; Schnittstellen BGM-1, BAB-1, BMZ-15, BRI-22 und Visier H6 L wie BASIC-15.
- Blatt-IDs `EA06`/`EA15` (nur ID); Tests `tests/test_extended_dauerfeuer.py` ([EXTENDED](docs/extended.md), [Bericht](docs/versions/0.22.md)).

## 0.20.0 Riftguard — EXTENDED-16 Schwert und EXTENDED-17 Glefe

- Neu: EXTENDED-16 „Sweepguard“ (`formgen/models/extended/e16_sweepguard.py`), ein Einhand-Säbel mit geschwungener, dreistufig geschichteter Klinge, Creme-Korbbügel als Negativraum und Ladebogen als Blickfang.
- Neu: EXTENDED-17 „Gorget“ (`formgen/models/extended/e17_gorget.py`), eine Glefe mit Rundschaft und vier Ringkragen im Takt, Keilklinge über der Schusslinie und Emitter-Laterne mit Fenster quer durch Rahmen und Schildflügel; Schnittstellen BGM-1 und BEC-1.
- Blatt-IDs `EA16`/`EA17`; nur die ID, kein Blattweg, keine Website ([EXTENDED](docs/extended.md)). `tools/extended_render.py` additiv: `--ref` (Vergleich mit BASIC-Referenz) und Detailausschnitte für Langformen.
- [Bericht](docs/versions/0.20.md)

## 0.19.0 Crucible — EXTENDED-10 und EXTENDED-11, Fusion und lineare Fusion

- Neu: EXTENDED-10 „Bellmouth“ (`formgen/models/extended/e10_bellmouth.py`), ein kompaktes Fusionsgewehr (0,56 m) mit runder Ladetrommel, Glutring als einzigem Blickfang und weitem Streutrichter; Schnittstellen BGM-1, BEC-1, BMZ-15, BRI-22 und Visier F1 wie BASIC-10.
- Neu: EXTENDED-11 „Collimator“ (`formgen/models/extended/e11_collimator.py`), ein langes lineares Fusionsgewehr (1,13 m) mit offenem Stabkäfig, quadratischen Fokusplatten in enger werdendem Takt und Fokuskegel; Linearkern als Blickfang, Zielfernrohr Z2 wie BASIC-11.
- `formgen/extended.py`: Register e10/e11 (Blatt-IDs `EA10`, `EA11`), `side_iou` reicht den Rahmen durch (Langwaffen bis f 940). `tools/extended_render.py`: Leuchtrolle `charge_core` für Energiewaffen; e01 unverändert.
- [Bericht](docs/versions/0.19.md)
## 0.18.0 Holster — EXTENDED-04 Handkanone und EXTENDED-05 Seitenwaffe

- Neu: EXTENDED-04 „Sledge“ (`formgen/models/extended/e04_sledge.py`), Handkanone mit Hammerkopf: schwerer Kopf mit Prallkammer auf schlankem Hals über offener Kehle, Zündauge als Blickfang.
- Neu: EXTENDED-05 „Duplex“ (`formgen/models/extended/e05_duplex.py`), kompakte Seitenwaffe als Doppeldeck: flacher Schlitten über tiefem Laufrohr, Schlitz dazwischen, Kapselanzeige als Blickfang.
- Blatt-IDs `EA04`/`EA05` (nur ID); Tests `tests/test_extended_faustwaffen.py` ([EXTENDED](docs/extended.md), [Bericht](docs/versions/0.18.md)).

## 0.17.0 Outrider — EXTENDED-02 und EXTENDED-03, Impuls- und Spähergewehr

- Neu: EXTENDED-02 „Cadence“ (`formgen/models/extended/e02_cadence.py`), ein Impulsgewehr als Bullpup-Monoblock: Parallelogramm-Silhouette (Kolben, Stirn, Fugen, Schlitze und Magazin um 15° geneigt wie der Griff), Trapez-Querschnitt, drei offene Taktschlitze mit Impulsspulen, Taktfenster mit drei Leuchtbalken als Blickfang.
- Neu: EXTENDED-03 „Meridian“ (`formgen/models/extended/e03_meridian.py`), ein Spähergewehr als koaxiale Rohrlinie: Rohrschaft, Gehäusetrommel und kanneliertes Vorderrohr auf der Laufachse, runde Stirn mit eingelassener Mündung, Wangenbrücke als Negativraum, Meridianlinie als Blickfang.
- `tools/extended_render.py --basic NN` rendert den eigenen BASIC-Piloten im selben AAA-Weg als Vergleich (additiv, eigener Stempel); Blatt-IDs `EA02`, `EA03` (nur ID).
- [Bericht](docs/versions/0.17.md)

## 0.15.0 Spearhead — EXTENDED-01, eigenständiges Automatikgewehr

- Neu: EXTENDED-01 „Spearhead“ (`formgen/models/extended/e01_spearhead.py`), ein Sci-Fi-Automatikgewehr der BASIC-Familie mit eigener Silhouette (Speerspitze: Oberlinie fällt, Unterlinie steigt, Draufsicht verjüngt), Fuller-Schlitz als Negativraum und Energiekern als einzigem Blickfang; Schnittstellen BGM-1, BMW-R, BMZ-15, BRI-22 wie BASIC-01, BASIC-01 unverändert.
- Neu: `formgen/extended.py` (Lader im BALLON-Snapshot, Quellhash, Seitensilhouette, Zusammenhang) und `tools/extended_render.py` (AAA-Ansichten mit BALLONs unverändertem `blender_build`, Kontaktbogen, Vergleich mit BA01).
- Blatt-ID `EA01` (Schema `E<Linie><NN>`, Nutzerentscheid); Blattweg und Website-Aufnahme folgen in einer eigenen Version ([EXTENDED](docs/extended.md)).
- [Bericht](docs/versions/0.15.md)

## 0.14.5 Patch pin45

- Pin auf Agent Tools 0.45.0 (`e5e0eb9`), Lader `ce` folgt; sonst keine Änderung.

## 0.14.4 Patch pin44-1

- Pin auf Agent Tools 0.44.1 (`d39ccd9`), Lader `ce` folgt; sonst keine Änderung.

## 0.14.3 Patch pin-0431 (nur Werkzeugstand)

- `tools_version` auf ce-agent-tools 0.43.1 (`8adca7d`): Postfach per Label `postfach` statt festem #16; `ce`-Lader neu geschrieben. `__version__` auf 0.14.3 (Cache-Schlüssel der Blätter werden dadurch veraltet).

## 0.14.2 Patch ci-voll (nur CI)

- Neuer PR-Check `check / quick`: volle Testsuite wie `./check` auf Linux mit BALLON am gepinnten Commit, verteilt auf drei Teiljobs nach Testklassen (etwa 20 min); Blender-, GPU-, Bild- und JavaScriptCore-Tests bleiben beim Nachtlauf auf dem Mac.

## 0.14.1 Patch skin-blaettern (Nachbesserung 0.12)

- 3D-Seite: Die Links für vor und zurück nehmen einen auf der Seite gewählten Skin mit; bisher galten sie nur für den Skin beim Laden. Doku 0.12 berichtigt (PR-Link, Silhouettenabnahme C/D offen, Merge-Ja).

## 0.14.0 Kitbash — Varianten-Baukasten je Roboter-Einzelteil

- Roboter: Katalog `formgen/models/robot/catalog` mit drei Formvarianten je Einzelteil für alle zehn Einzelteile, wirksam in RA01 und RA02 (Feld/Aufsatz oder neuer Ersatzmodus); Kopfvarianten über Helmgruppen und Aufsätze, Unterarm- und Handmaße als Parameter. Register v2 mit `[lines.parts]`, Linien B–E sind neue Roboter aus diesen Varianten ([Roboter](docs/robot.md#varianten-baukasten-014)).
- RA02: zwei Fehler behoben: neue Teile und Feldänderungen am linken Arm saßen ungespiegelt (Bizepskolben 103 mm daneben), und die Details des Rückenmoduls hingen an der Rückenplatte (ohne Modul 160 mm hinter dem Rumpf in der Luft).
- Neu: `python -m formgen.robot.variety --teile` misst die Vielfalt je Einzelteil.
- [Bericht](docs/versions/0.14.md)

## 0.13.0 Gantry — Bauteilproportionen der Roboterlinien

- Roboter: `PARAMS['proportion']` mit vier Faktoren (Schulter, Rumpf, Beine, Rückenmodul) für beide Basic-Typen; Linien B–E setzen sie im Register, dazu `arm_bulk`. Die acht Linienblätter weichen in der kleinsten Ansicht 0,86–0,96 (IoU) von A ab und untereinander 0,81–0,93 ([Roboter](docs/robot.md#proportionen-013)). Standard 1,0 ändert nichts, A und die Abnahme von RA01 bleiben.
- RA02: Fehler behoben, bei dem jede Profiländerung Konstruktorteile ohne gemessenes Gegenstück anhängte (30 bei den Beinen, ein Teil bei −9922 mm); neue Teile entstehen nur noch für Merkmale, die der Standard nicht kennt.
- Neu: `python -m formgen.robot.variety` misst die Vielfalt der Roboterlinien (Silhouetten-IoU in drei Ansichten).
- [Bericht](docs/versions/0.13.md)

## 0.12.0 Livery — Roboterlinien B–E, Skinwechsel in der 3D-Ansicht

- Roboter: vier neue Linien Night Watch (B), Signal (C), Field Olive (D), Cobalt Line (E) für beide Basic-Typen, zusammen zehn Blätter `RA01`–`RE02`. Eigener Skin je Linie (`nachtwache`, `signal`, `feldoliv`, `kobaltblau`, nur Farben, `robot = true`), C und D ändern zusätzlich den Armquerschnitt (`arm_bulk`). `python -m formgen.robot --list` zeigt das Register ([Roboter](docs/robot.md#linien-und-liveries-012)).
- Website: Die 3D-Seite wechselt den Skin live (Roboter: Roboter-Skins, Waffen: Farbskins), der Skin steht in der Adresse und bleibt beim Blättern. Roboterseite mit Suche und Linienfilter, Farbpunkte des Skins auf Roboter- und Waffenkarten, Roboter nach Kennbuchstabe sortiert ([Website](docs/website.md#skinwechsel)).
- [Bericht](docs/versions/0.12.md)

## 0.11.5 Patch pin42

- Pin auf Agent Tools 0.42.0 (`e1c2ddf`), Lader `ce` folgt; sonst keine Änderung.

## 0.11.4 Patch skinfix

- Blatt: Der Haupt-Skin der Variante steht als erstes, markiertes Feld in der Skin-Übersicht; bisher fehlte er bei 8 von 12 Linien.
- GLB und 3D-Seite: `asset.skin_glb` schreibt die Skinfarben der Linie in die Materialien, Skin im Cache-Schlüssel; bisher trugen alle Waffen die Standardfarben.

## 0.11.3 Patch pin40

- Pin auf Agent Tools 0.40.0, sonst keine Änderung.

## 0.11.2 Patch pin37

- Pin auf Agent Tools 0.37.0 (Waybill), sonst keine Änderung.

## 0.11.1 Patch runde

- Trimline-Runde: Pin auf Agent Tools 0.36.2, `AGENTS.md` ohne veraltete Kopien globaler Regeln.

## 0.11.0 Keystone — RoboterBasic-02 als RA02

- RoboterBasic-02 steht im Register und auf der Website: 554 Teile, gemessen aus `robot_v2.blend`, Blatt `RA02`, 3D und Markierung wie RA01. Silhouette gegen die Quelle bestanden (Front und Rücken IoU 0,9273, Seiten 0,9995).
- `silhouette --typ` misst jeden Basic-Typ in seiner Referenzhaltung.
- [Bericht](docs/versions/0.11.md)

## 0.10.0 Chamfer — RoboterBasic-01 optisch auf dem Stand der Waffen

- Fasen: 344 Teile von RA01 tragen Fasen wie BALLON 14bd78d (`formgen/robot/bevel.py`, 30°, zwei Segmente, nach den Fugen); Helm H 80 und Leitungen unverändert. Silhouette besser als zuvor, IoU ≥ 0,9990.
- Cycles: `tools/robot_cycles.py` misst Weiß-Graphit am AAA-Licht; 6 von 9 Rollen im Rahmen, vom Nutzer am Bild angenommen. Eingangsfarben in `[skins.weiss_graphit.aaa]`, GLB und Blatt unverändert.
- [Bericht](docs/versions/0.10.md)

## 0.9.0 Sentry — RoboterBasic-01 im Repo, Website mit Navigation, 3D und Markierung

- Roboter: RoboterBasic-01 (`RA01`) mit zehn Einzelteilen, vier Baugruppen und A-Position als Python-Modell unter `formgen/models/robot/`, Körper und Arme parametrisch aus BALLON 14bd78d, Helm H 80 als offen ausgewiesene Flächendaten. Register `data/robots.toml` als Linie × Basic-Typ, vorbereitet für `RA02`, Bau `python -m formgen.robot` ohne Blender, Skin `weiss_graphit`, keine Critic-Verbindung ([Roboter](docs/robot.md)).
- Website: `out/index.html` mit Navigation, getrennte Seiten Waffen und Roboter, 3D-Ansicht und Markierung für alle 205 Modelle, offline per `file://`, Three.js 0.186.1 fest im Repo ([Website](docs/website.md)). R01/R02 erscheinen nicht mehr.
- Format `formgen/change-request` v1 für Waffen und Roboter, Altdateien `formgen/robot-change-request` werden migriert. 3D-Daten als eigenes Release-Zip.
- Regel „Roboter ruhen / Zielbilder anfordern“ gestrichen (Nutzerentscheid 05.11.2026).

## 0.8.2 — Patch kern-sweep

- Nur Doku und Konfiguration: AGENTS.md auf den harten Kern 1–8 und Repo-Eigenes gekürzt (CLAUDE.md importiert sie), LESSONS auf wiederkehrende Fallen gekürzt (Rest in `LESSONS-lang.md`), Werkzeug-Pin 0.35, `core_paths`, `docs.changelog`.

## 0.8.1 — Patch visierfix

- Visiertausch: `sight_emitter` behält die Leuchtbewegung des Grundvisiers (BE10–BH10, BJ10–BL10); BE14–BH14 sitzen wie der Pilot seitlich auf der Schiene (BALLON `side_mount`) statt im Rohr.
- Raster: Trommel (`cylinder`, alle Linien BASIC-04) ohne helle Innenkanten, sie wirkte wie Glas; Netz, Normalen und GLB waren in Ordnung.

## 0.8.0 Hallmark — Design-Serien wie in v1: vier eigene Formensprachen

- Vier neue Linien × 17 Typen (68 Blätter, gesamt 204): J Cold Shard (Stealth-Facetten), K Bolt Works (Werkstatt-Prototyp), L Cube Blocks (Cube-Escape-Farbwelt), M Pearl Drift (organisch-glatt). Neuer Parameter `series` (`formgen/series.py`): Verkleidungen außen auf dem Piloten aus BALLONs Kit-Vokabular, eigene Palette (`skins.toml`, `formgen = true`) und Leuchtführung.
- Funktion bleibt: vorhandene Teile, Anker, Weltpunkte, Aktionen unverändert; Schalen schneiden sich um Wege bewegter Teile, Griffe, Hände, Auswurf, Leuchtanzeigen, Sichtlinie und Mündung (`tests/test_series.py`, Gegenprobe rot). Bake-Paket 2 je Serie von BALLON angenommen. Vielfalt gegen A: Schwelle 0,95 statt 0,98. Bericht: [0.8](docs/versions/0.8.md).

## 0.7.0 Waypoint — BALLON 0.41/0.42 übernommen: Weltpunkte, Paket 2, neuer Pin

- BALLON-Pin fe4a5dc (0.42); Bau über `blender_build.main(W, base)` (`basic/variant.as_module`) statt Modul in `sys.modules`, Bake über `export_unity.bake_weapon(arms=False)` – Waffenatlas ohne Arme, Regel beider Wege. Linie A weiter bytegleich zu BALLONs Neubau.
- Weltpunkte `POINTS` (Auswurf, Griffkontakte) folgen im Generator ihren Teilen wie die Anker (Dehnen, Stauchen, Spiegeln, Magazin, Tausch, drop); Bake-Paket `format_version` 2 mit Datensatz `model`, Format 1 bleibt lesbar. Probe BG02 in BALLON angenommen (Unity-Tests grün), als Paket 1 abgelehnt. Bericht: [0.7](docs/versions/0.7.md).

## 0.6.0 Hangar — Alle Linien auf den Spiel-Piloten, Asset-Stufe in der Pipeline

- Nutzerentscheid 242: jede Linie A–H nimmt den neuesten BALLON-Piloten (`base = "pilot"`, heute v2.1) als Grundform; BASIC-16/17 ohne Piloten bleiben auf der Formstudie, im Blatt „Formstudie – kein Pilot“. Linie A = Pilot unverändert. Vielfalt auf Pilotbasis: C/E zusätzlich kurze Mündung und Magazin, D längere Wurfarme (sonst 6 Blätter über 0,98); 119/119 ≤ 0,9752.
- Stufe `asset` fest nach `geometry`: GLB je Blatt über BALLONs unverändertes Kit am Pin, Stufen-Cache, Index `out/assets/index.json`; AAA-Bake nur mit `--bake <IDs>` unter `ce lock gpu`, gecacht als `out/assets/<ID>.bake.zip`. Linie A 17/17 bytegleich zu BALLONs Neubau (`tools/line_a_parity.py`). Blatt-Spec Version 3 (`pilot`) mit Migration 2→3. Bericht: [0.6](docs/versions/0.6.md).

## 0.5.0 Forge — Machbarkeitsnachweis Asset-Backend (BALLON-Kit; Arbeitsnummer 0.3, Nutzerentscheid 239)

- Waffen-GLB je Blatt-ID über BALLONs unverändertes `tools/blender_build.py` (gepinnter Schnappschuss, Blender 5.2.2 headless): `python -m formgen.asset BA01 …` → `out/assets/<ID>.glb` mit Cache und SHA-Index; noch keine Pipeline-Stufe (nach 0.4).
- BA01 bytegleich zu BALLONs Neubau am Pin, dreiecks- und materialgleich zu BALLONs Cache-GLB (`tools/ballon_compare.py --asset`); BB01/BC01 gebaut; Kit baut `xprof` (16/16 Piloten objektgleich zum Unity-Export). Spielpaket (FBX, AAA-Atlas) als Probe. Bericht: [0.5](docs/versions/0.5.md).

## 0.4.0 Mosaic — Variantenbaukasten

- Acht Linien × 17 Typen = 136 Blätter: neu D Refit, E Lantern, F Heavy Frame, G Skeleton, H Long Watch; B/C erhalten Wurfarmlänge (Bogen war formgleich). Alle acht BALLON-Skins im Einsatz.
- Baukasten aus BALLON-Bausteinen: Visiertausch (Visier-Baukasten v3, Zielfernrohr nur 03/09/11), Schaft S1/S2, Griff v2.1, Magazin, Mündung, Leuchtstreifen, Wurfarme; v2.1-Piloten als zweite Grundform (`base = "v21"`), dafür Form `xprof`.
- Gesteuerter Zufall: Bereiche je Linie, Seed aus Blatt-ID + Linie, bitgleich mit PYTHONHASHSEED 1/42; Blatt-Spec v2 mit Migration aus v1. Vielfaltstest (IoU ≤ 0,98, gemessen ≤ 0,973) und Designvertrag-Prüfung. Bericht: [0.4](docs/versions/0.4.md).

## 0.2.0 Anvil — Waffen-Pipeline auf BALLON-Basis

- Neuaufbau nach v1-Prinzip: Variantenregister (A Baseline, B Long Reach, C Close Quarters) × 17 BALLON-Typen = 51 Blätter mit Spec, Prompts, Ansichten, Vorschau, Viewer und Release-Probelauf.
- Grundform je Typ ist BALLONs Modell per Quellhash (gepinnter Commit, `git archive`, nur gelesen); Generator ändert nur über Parameter (front/rear/drop/Skin). Baseline gegen BALLONs GLB: Seiten-IoU ≥ 0,985, Maße auf 0,01 mm (außer drei Zielfernrohr-Höhen, BALLON-Kegeldefekt).
- Stufen-Cache mit Quellen-Closure des Stufencodes und Umgebung im Schlüssel; Manifest gebündelt, warmer Lauf aller 51 Blätter 3,2 s. Blatt-Spec `formgenv2/weapon-sheet-spec` v1 mit Schema und Migrationspflicht.
- Entscheid 234 A: R01-Rücken-Ausnahme je Referenzmaske (IoU ≥ 0,88, Band 0 ≤ 1,10); Seiten-Band 0 (1,42) bleibt Entscheidung. Bericht: [0.2](docs/versions/0.2.md).

## 0.1.0 Contour — technischer Zwischenstand, nicht abgenommen

- Kit-Modelle, manifold3d-Geometrie, eigener Rasterizer und Artefaktcache; Legacy-Geo bleibt separat kompatibel.
- Blätter, Specs, Prompts, Galerie, Geo-Export und lokal prüfbarer Releasepfad; BASIC-Roboter als neutraler und Ready-Entwurf.
- GEOM4/RASTER5: echte Bfont-Glyphen, vier Endringfasen, Legacy-Herooberflächen und einzeln zugängliche159Geo-Importe;202Quick- und24Rastertests, vollständiger Zweitlauf0gebaut/82Treffer.
- GEOM5/SPEC4: fünf zusätzliche W01-Fasen, Spec2-konforme Flächenfarbanteile und geometrisch geprüfte Schulter-/Nacken-/Hüftkorrekturen;221Quick-Tests,33Bauten/49Treffer, danach0/82; R01nun3/4IoUs und37/40Breitenbänder, weiterhin nicht abgenommen.
- GEOM6: vier Cut-Profilfasen und eine echte Blindtaschenfase, toleranzfeste Butt-Pad-Stationen, lokale Oberarmwange;55gezielteTests,234Quicktests mit gezielt behobenem Alt-Testfehler,31Bauten/51Treffer, danach0/82. Sieben variable Cut-Fasen und Roboter-Gesamtabnahme bleiben offen.
- GEOM7: sieben Post-Cut-BRep-Fasen mit zwingender Selbstschnittprüfung, Kopf-Innenwände und lokale Hinterkopf-Freistellung;244Quicktests,31Bauten/51Treffer, danach0/82. Reale Blender-Abweichungen dokumentiert; R01weiter3/4IoUs und37/40Breitenbänder.
- GEOM8: gemeinsamer konservativer BRep-Fasenclamp, alle sieben Blendervergleiche verbessert; maximale Volumendifferenz 0,499 %, Bounds 0,083772 mm. 247 Quicktests, 31 Bauten / 51 Treffer, danach 0 / 82; R01-Abnahme weiter offen.
- Offene Modell-/Bild-/Releaseabnahme und Prüfbelege: [Versionsbericht](docs/versions/0.1.md).
