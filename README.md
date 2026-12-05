# Formgen v2 · Swift

Die [Seriennamen für alle 17 BASIC-Typen](docs/seriennamen.md) ordnen jedem Typ ein Präfix für die zwölf Modellfamilien zu.

Das [Swift-Familienregister](docs/versions/0.78.md) umfasst 204 Blätter. Jede der zwölf Familien hat ein Modell für jeden der 17 Typen. In der Spindle-Familie reicht die Reihe vom Automatikgewehr SA01 Swift-Spindle bis zur Glefe SA17 Pennant-Spindle. Die Linien A–H und J–M tragen ihre eigenen [Motive](docs/versions/0.71.md).

Der lokale Serienbau läuft mit `./ce lock blender -- .venv/bin/python -m formgen.pipeline --series Swift`. Für Typ 03 bis 17 wählt der Serienname die zwölf Modelle des jeweiligen Typs aus. Mit `--series Afterglow` erhält man alle Spurgewehre in der freigegebenen Laufrevision, mit `--series Pennant` alle Glefen.

Der gemeinsame Bau aller registrierten Waffen läuft mit `./ce lock blender -- .venv/bin/python -m formgen.pipeline --all-weapons`. Dazu gehören die BASIC- und EXTENDED-Linien, Volt, Swift, ZERO und DaVinci.

0.61 – **EXTENDED als Blätter: EA01–EA17 und die Linien EB–EN (221) über die Pipeline, Serie „EXTENDED-Serie“ auf der Website, Linie T (BT01–BT13) gelöscht, ein Namensstandard für alle Serien** ([Bericht](docs/versions/0.61.md)). 0.60 – **Linie T (0.24–0.40, BT01–BT13) als ein Block** ([Bericht](docs/versions/0.60.md)). 0.52 – **Serie DaVinci: DaVinci-01 „Linea“ (Premium-Automatikgewehr, `DA01`) mit Signature-Skin „Sfumato“** ([Bericht](docs/versions/0.52.md), [DaVinci](docs/davinci.md)). 0.49 – **ZERO-03 „Cascade“, Impulsgewehr in drei leuchtenden Stufen** ([ZERO](docs/zero.md#zero-03-cascade), [Bericht](docs/versions/0.49.md)). 0.46 – **ZERO-01 „Crosshair“ (offenes Nullrahmen-Gehäuse) und ZERO-02 „Facet“ (Facettenkeil), die ersten Automatikgewehre der ZERO-Reihe** ([ZERO](docs/zero.md), [Bericht](docs/versions/0.46.md)). 0.40 – **Moraine** (BT13, [Versionsbericht](docs/versions/0.40.md)). 0.39 – **Filament** (BT12, [Versionsbericht](docs/versions/0.39.md)). 0.37 – **Plover** (BT11, [Versionsbericht](docs/versions/0.37.md)). 0.36 – **Calyx** (BT10, [Versionsbericht](docs/versions/0.36.md)). 0.35 – **Avocet** (BT09, [Versionsbericht](docs/versions/0.35.md)). 0.34 – **Skiff** (BT08, [Versionsbericht](docs/versions/0.34.md)). 0.33 – **Lark** (BT07, [Versionsbericht](docs/versions/0.33.md)). 0.32 – **Tern** (BT06, [Versionsbericht](docs/versions/0.32.md)). 0.31 – **Swift** (BT05, [Versionsbericht](docs/versions/0.31.md)). 0.30 – **Ladesiegel für Cairn** ([Versionsbericht](docs/versions/0.30.md)). 0.29 – **Cairn** (BT04, offene Visierung, 44,83 mm Gesamtbreite, [Versionsbericht](docs/versions/0.29.md)). 0.27 – **Heron** (BT03, Z1 „Tropfen“, [Versionsbericht](docs/versions/0.27.md)). 0.26 – **Vesper** (Blatt BT02, 51,0 mm Gesamtbreite, [Versionsbericht](docs/versions/0.26.md)). 0.24 – **TRESTLE im BASIC-Pass** (EXTENDED-18, Blatt BT01, [Versionsbericht](docs/versions/0.24.md)). 0.22 – **EXTENDED-06 „Wishbone“ (Maschinenpistole, Gabelbein) und EXTENDED-15 „Flywheel“ (Maschinengewehr, Schwungrad)** ([Bericht](docs/versions/0.22.md), [EXTENDED](docs/extended.md)). 0.20 – **EXTENDED-16 „Sweepguard“ (Schwert) und EXTENDED-17 „Gorget“ (Glefe)** ([Bericht](docs/versions/0.20.md), [EXTENDED](docs/extended.md)). 0.19 – **EXTENDED-10 „Bellmouth“ und EXTENDED-11 „Collimator“, Fusion und lineare Fusion der EXTENDED-Familie** ([Bericht](docs/versions/0.19.md), [EXTENDED](docs/extended.md)). 0.18 – **EXTENDED-04 „Sledge“ (Handkanone) und EXTENDED-05 „Duplex“ (Seitenwaffe)** ([Bericht](docs/versions/0.18.md)). 0.17 – **EXTENDED-02 „Cadence“ (Impuls, Bullpup) und EXTENDED-03 „Meridian“ (Späher, Rohrlinie)** ([Bericht](docs/versions/0.17.md), [EXTENDED](docs/extended.md)). 0.15 – **EXTENDED-01 „Spearhead“, ein eigenständiges Automatikgewehr der BASIC-Familie** ([Bericht](docs/versions/0.15.md), [EXTENDED](docs/extended.md)). 0.13 – **Bauteilproportionen der Roboterlinien B–E** ([Bericht](docs/versions/0.13.md)). 0.12 – **Roboterlinien B–E und Skinwechsel in der 3D-Ansicht** ([Bericht](docs/versions/0.12.md)). 0.11 – **RoboterBasic-02 als `RA02` neben RoboterBasic-01** ([Bericht](docs/versions/0.11.md)). 0.10 – **RoboterBasic-01 mit Fasen, Weiß-Graphit am AAA-Licht gemessen** ([Bericht](docs/versions/0.10.md)). Seit 0.9 **Waffen und Roboter auf einer Website mit 3D und Markierung.** Einstieg `out/index.html`, offline per `file://` ([Website](docs/website.md)). Heute zwei Basic-Roboter, RoboterBasic-01 (`RA01`) und RoboterBasic-02 (`RA02`), fest in diesem Repo, ohne Verbindung zu Critic ([Roboter](docs/robot.md)).

**Varianten der echten BALLON-Spielwaffen, jetzt mit Design-Serien.** Zwölf vollständige Linien mit je 17 Typen ergeben 204 Konzeptblätter (Linie T seit 0.61 gelöscht) auf dem neuesten
BALLON-Spielpiloten je Typ (BASIC-16/17 ohne Piloten: Formstudie, im Blatt gekennzeichnet): acht Parameterlinien aus BALLON-Bausteinen (Visier v3,
Schaft S1/S2, Griff v2.1, Längen, Leuchtstreifen) und vier Serien mit eigener Formensprache (Stealth-Facetten, Werkstatt-Prototyp, Cube-Farbwelt,
organisch-glatt), mit gesteuertem Zufall (Seed je Blatt), Spec, Prompts, GLB über BALLONs Blender-Kit (Stufe `asset`, AAA-Bake auf Anforderung),
Ansichten, Vorschau und Viewer; jede Stufe inhaltsadressiert gecacht.
Formgen v1 bleibt eingefrorenes Archiv.

Einstieg: [Regeln](AGENTS.md), [Generator und Pipeline](docs/generator.md), [Cache](docs/cache.md),
[Modellsprache](docs/modellsprache.md), [Versionsbericht 0.9](docs/versions/0.9.md).

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements-lock.txt
./check
.venv/bin/python -m formgen.variants list
.venv/bin/python -m formgen.pipeline --stages geometry,specs,prompts      # Daten ohne Bilder
~/Claude/cubeescape-nexogen/ce lock blender -- sh -c "cd $PWD && .venv/bin/python -m formgen.pipeline"   # alles (Mac, Blender für asset)
~/Claude/cubeescape-nexogen/ce lock gpu -- sh -c "cd $PWD && .venv/bin/python -m formgen.pipeline BA01 BD01 --bake BA01,BD01"   # AAA-Bake
.venv/bin/python -m formgen.release_assets $(ls out/specs | grep '^B' | sed 's/.spec.json//')            # lokaler Release-Probelauf
```

Grundlage: BALLON-Commit aus `config.toml › [ballon]` (nur gelesen, `git archive`). Neue Variante:
`python -m formgen.variants new <Buchstabe> "<English Name>" "<Idee>" --skin … [--base pilot|standard|v21] --param front=[1.0,1.1] --param 'sight=["zinken"]' …`.
Vielfalt messen: `python -m formgen.variety` (Silhouetten-IoU jeder Linie gegen die Baseline); Serien untereinander mit `--variants J,K,L,M --pairs`.
Design-Serien (0.8): Parameter `series` in `data/variants.toml`, Formensprachen in `formgen/series.py`, Belege mit `tools/series_evidence.py`, Abnahme durch BALLON mit `tools/ballon_accept.py`.
Viewer `out/index.html`, Blätter `out/sheets/`, im Repo nur `out/specs/` und `out/prompts/` (Golden in `tests/golden.json`).
Zeiten je Stufe: `out/timing.json`. Messwerkzeuge: `tools/measure_v1.py`, `tools/measure_v2.py`, `tools/ballon_compare.py`,
`tools/line_a_parity.py` (Linie A gegen BALLONs Neubau), `tools/bake_check.py` (Bake gegen BALLONs Unity-Atlas).

## Contour-Bestand (0.1)

Roboter R01 und die Contour-Piloten (W01, KG02/VS02 als v1-Geo-Prüfeingänge) bauen weiter über `formgen.build`;
sie sind nicht Teil der Waffen-Pipeline. Entscheid 234 A deckt den R01-Rücken ([Ausnahmen je Referenz](docs/acceptance-exceptions.json));
Seiten-Band 0 (1,42) wartet auf eine Nutzerentscheidung. Der aktuelle Roboter ist RoboterBasic-01 ([Roboter](docs/robot.md)); R01/R02 stehen nicht auf der Website.

```sh
.venv/bin/python -m formgen.build --dummy
.venv/bin/python -m formgen.build --dummy  # 0 gebaut
.venv/bin/python -m formgen.build W01 KG02 VS02 R01 --stages specs,prompts,geo
```

Bilder nur auf dem Mac unter der gemeinsamen GPU-Sperre; `ce` aus Nexogen
wechselt sein Arbeitsverzeichnis, daher absolute Pfade bzw. PYTHONPATH:

```sh
~/Claude/cubeescape-nexogen/ce lock status
~/Claude/cubeescape-nexogen/ce lock gpu -- env PYTHONPATH="$PWD" "$PWD/.venv/bin/python" -m formgen.build W01 KG02 VS02 R01 --jobs 2
.venv/bin/python -m formgen.release_assets W01 KG02 VS02 R01
```

Standardbau ist inkrementell. `--force-views`/`--force-sheets` nur gezielt verwenden.
Viewer: `out/index.html`, Blätter: `out/sheets/`, JSON: `out/specs/`, `out/prompts/`,
`out/geo/`. Geo/Blätter/Bilder und Release-ZIPs sind nicht Teil von Git.
Der Releasebefehl erzeugt ausschließlich ein lokales Testarchiv, keine Veröffentlichung.

Ohne ID-Auswahl werden die vier Prüfmodelle gebaut. Die vorbereiteten159
v1-Geos können einzeln über die vorhandene Pipeline gewählt werden:

```sh
.venv/bin/python -m formgen.build KC01 --legacy-dir ~/Library/Caches/CubeEscapeFormgen/imports/v1 --stages specs,prompts,geo
```

Benötigte Visier-Specs werden mitgeliefert; zusätzliche Visierbilder entstehen
dadurch nicht. Ohne ID-Auswahl bleibt auch mit`--legacy-dir` der Vierpilotbau.
Der Datenprobelauf aller159 Modelle lieferte636Artefakte, danach0 gebaut/636 Treffer;
alle159Geo-Exporte wurden wieder geladen. Die Bibliothek wurde nicht vollständig gerendert.
W01 s native Geo-Erweiterung und figure-geo1 sind ausdrücklich keine bestätigten
Toolgen-Abnehmerverträge. Siehe [Geo-Verträge](docs/geo-export.md).

Seit der Nutzerentscheidung vom 27.10.2026 sind die geprüften GEOM8-Fasen
das akzeptierte W01-Ziel. Die native Toolgen-Anpassung ist zurückgestellt;
die lokale Roboterabnahme bleibt davon unabhängig erforderlich.

Lokale Fußabnahme vom 27.10.2026: Rücken-IoU 0,8859 und Fußband 0 in Rücken/Seiten scheiterten an
Referenzkonflikten der Originale; mit Entscheid 234 A (02.11.2026) gilt eine begründete Ausnahme nur für die
R01-Rückenmaske, allgemeine Grenzen unverändert; Seiten-Band 0 offen ([Bericht 0.1](docs/versions/0.1.md), [0.2](docs/versions/0.2.md)).
