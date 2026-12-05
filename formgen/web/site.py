"""Website unter out/: Start, Waffen, Roboter und eine 3D-Seite; läuft offline per file://, ohne node und ohne Netz.

Jede Datei ist ein Artefakt aus formgen/cache.py; ohne --force entsteht nur Fehlendes. Blätter (out/sheets) bleiben unberührt.
Es erscheinen nur Blätter mit bekanntem Spec-Format, Waffen (`formgenv2/weapon-sheet-spec`) und Roboter (`formgenv2/robot-sheet-spec`).
Beschreibung: docs/website.md. Die GLBs liegen je Blatt als Base64 in out/models3d/<ID>.js, weil fetch unter file:// scheitert.
"""
from __future__ import annotations

import base64
import hashlib
import html
import json
import tomllib
from pathlib import Path

from .. import spec as model_spec, wspec
from ..models.weapons.authored import AUTHORED, EXTENDED, SERIES
from ..cache import Artifact, canonical, file_hash, run_artifacts
from ..versions import VIEWER

SITE = 2
HERE = Path(__file__).resolve().parent
from ..robot.spec import FORMAT as ROBOT_FORMAT, VERSION as ROBOT_VERSION
SKINS = HERE.parent.parent/'skins.toml'
SWATCH_ROLES = ('shell', 'graphite', 'trim', 'energy')
ROBOT_FIELDS = ('id', 'name_de', 'kind', 'line', 'skin', 'dimensions_mm', 'parts', 'assemblies', 'groups')
THREE = json.loads((HERE/'vendor/three.json').read_text(encoding='utf-8'))
WEB_FILES = {'site.css': 'site.css', 'site.js': 'site.js', 'viewer3d.js': 'viewer3d.js', 'markierung.js': 'markierung.js',
             'change-request.js': 'change-request.js', THREE['file']: f"vendor/{THREE['file']}",
             THREE['license_file']: f"vendor/{THREE['license_file']}"}
PAGES = {'index.html': 'start', 'waffen.html': 'waffen', 'roboter.html': 'roboter', '3d.html': 'modell'}
NAV = (('index.html', 'Start', 'start'), ('waffen.html', 'Waffen', 'waffen'), ('roboter.html', 'Roboter', 'roboter'))
esc = html.escape
# Kategorien der Waffenseite nach Einsatz; Schlüssel = BASIC-Typnummer (Volt-NN folgt der Nummer seines Typs)
CATEGORIES = (('gewehre', 'Gewehre', ('01', '02', '03', '09')),
              ('handwaffen', 'Handwaffen', ('04', '05', '06')),
              ('energie', 'Energiewaffen', ('10', '11', '12')),
              ('schwer', 'Schwere Waffen', ('08', '13', '14', '15')),
              ('bogen-nahkampf', 'Bogen und Nahkampf', ('07', '16', '17')))
HIDDEN = frozenset({'VA01'})   # 0.61: Kit-Modell Longspan nicht auf der Website (Nutzer 29.11.2026: „kann praktisch weg“); Modell und ID bleiben
# Anzeige und Reihenfolge; ein Standard für alle Serien (Nutzer 29.11.2026): „<NAME>-Serie“, Linie „<Buchstabe> · <Name>“, Karte „Waffentyp · Linie“
FAMILIES = {'basic': ('BASIC-Serie', 0), 'extended': ('EXTENDED-Serie', 1), 'volt': ('VOLT-Serie', 2), 'swift': ('SWIFT-Serie', 3), 'zero': ('ZERO-Serie', 4), 'davinci': ('DAVINCI-Serie', 5), 'kit': ('KIT-Serie', 6)}


def robot_spec(doc: dict) -> dict:
    """Roboter-Blatt prüfen; neuere oder unvollständige Specs brechen ab statt still angenommen zu werden."""
    if doc.get('version') != ROBOT_VERSION:
        raise ValueError(f"Unbekannte Version von {ROBOT_FORMAT}: {doc.get('version')!r}")
    missing = [k for k in ROBOT_FIELDS if k not in doc]
    if missing or doc['kind'] != 'robot':
        raise ValueError(f'Roboter-Spec unvollständig: {missing or "kind"}')
    return doc


def skin_palettes(path=SKINS) -> dict:
    """Farbskins für den Wechsel in der 3D-Ansicht: Rolle → Hex je Skin, getrennt nach Roboter und Waffe; Textur-Skins fehlen, sie sind keine reine Farbe."""
    data = tomllib.loads(Path(path).read_text(encoding='utf-8'))
    base = {role: spec['color'] for role, spec in data['roles'].items() if 'color' in spec}
    out = {'robot': [], 'weapon': []}
    for sid, skin in data['skins'].items():
        if skin.get('kind') != 'Farbe':
            continue
        kind = 'robot' if skin.get('robot') else 'weapon'
        out[kind].append({'id': sid, 'de': skin['de'], 'roles': {**base, **skin.get('roles', {})}})
    return out


def swatches(skin_id: str, palettes: dict) -> list[str]:
    for entry in palettes['robot'] + palettes['weapon']:
        if entry['id'] == skin_id:
            return [entry['roles'][role] for role in SWATCH_ROLES]
    return []


def count(value) -> int:
    return len(value) if isinstance(value, (list, dict)) else int(value)


def part_labels(spec: dict) -> dict:
    parts = spec['parts'] if isinstance(spec['parts'], list) else []
    # Reihenfolge am Körper nur für Modelle mit Baugruppen-Ebene; Waffen bleiben alphabetisch
    return {'order': [a['id'] for a in spec['assemblies']] if spec.get('groups') else [],
            'parts': {p['id']: p['name_de'] for p in parts if isinstance(p, dict) and p.get('id') and p.get('name_de')},
            'assemblies': {a['id']: a['de'] for a in spec['assemblies']},
            'families': [{'id': g['id'], 'de': g['de']} for g in spec.get('groups', [])]}


def collect(out) -> list[dict]:
    """Waffen nach BASIC-Typ und Variante, dann Roboter; Blätter ohne Vorschau oder bekanntes Spec-Format fehlen."""
    out, found, palettes = Path(out), [], skin_palettes()
    for path in sorted((out/'sheets').glob('*.dc.html')):
        sid = path.name.removesuffix('.dc.html')
        spec_path = out/'specs'/f'{sid}.spec.json'
        if not (out/'previews'/f'{sid}.webp').exists() or not spec_path.exists():
            continue
        spec = json.loads(spec_path.read_text(encoding='utf-8'))
        has_3d = (out/'assets'/f'{sid}.glb').is_file()
        if spec.get('format') == wspec.FORMAT:
            spec = wspec.migrate(spec)   # unbekannte oder neuere Versionen brechen ab
            t, v = spec['type'], spec['variant']
            found.append({'id': sid, 'kind': 'weapon', 'name': spec['name_de'], 'has_3d': has_3d, 'labels': part_labels(spec),
                          'variant': v['letter'], 'variant_name': v['name'], 'skin_id': v.get('skin'), 'swatches': swatches(v.get('skin'), palettes),
                          'group': f"BASIC-{t['num']} · {t['type_de']} ({t['type_en']})",
                          'note': f"{spec['dimensions_mm']['length']:.0f} mm",
                          'type_num': t['num'], 'type_de': t['type_de'], 'type_en': t['type_en'], 'family': 'basic',
                          'line': f"basic-{v['letter']}", 'line_name': f"{v['letter']} · {v['name']}"})
        elif sid in HIDDEN:
            continue
        elif sid in AUTHORED and spec.get('format') == 'cubeescape-design/weapon-spec':
            model_spec.validate(spec)
            sheet = spec['sheet']
            if sheet['id'] != sid:
                raise ValueError(f"Blatt und Spec widersprechen sich: {sid} / {sheet['id']}")
            series = next((name for name, ids in SERIES.items() if sid in ids), '')
            labels = {p['source_id']: p['label'] for p in spec['parts']}
            assemblies = {p['assembly']: p['assembly'] for p in spec['parts']}
            type_de, skin = spec['weapon']['name_de'], getattr(AUTHORED[sid], 'skin', 'standard')
            if series == 'Swift':
                letter, word = sheet['variant'], sheet['nick'].removeprefix('Swift-')
                family, line = 'swift', f'swift-{letter}'
                line_name = f'{letter} · {sheet["nick"].split("-", 1)[-1]}'
                name = f'{type_de} · {word}'
            elif series in ('ZERO', 'DaVinci'):
                family = series.lower()
                line, line_name = f'{family}-{sid[1]}', f'{sid[1]} · Grundform'
                name = f'{type_de} · {sheet["nick"]}'
            elif series:      # Volt wie BASIC: Linie = Kennbuchstabe der Blatt-ID (sheet.variant ist bei K leer) und Name aus dem Kurznamen
                letter, word = sid[0], sheet['nick'].removeprefix(series).strip()
                family, line, line_name, name = 'volt', f'volt-{letter}', f'{letter} · {word}', f'{type_de} · {word}'
            elif sid in EXTENDED:   # 0.61: Linie A–N aus der Blatt-ID; Modellname nur auf dem Blatt und in der Suche (nick)
                word = AUTHORED[sid].line_name
                family, line, line_name, name = 'extended', f'extended-{sid[1]}', f'{sid[1]} · {word}', f'{type_de} · {word}'
            else:
                family, line, line_name, name = 'kit', f'kit-{sid}', sheet['nick'], sheet['nick']
            colors = swatches(skin, palettes)
            if family == 'swift' and not colors:
                colors = next(p['swatches'] for p in spec['palette'] if p['on_sheet'])
            found.append({'id': sid, 'kind': 'weapon', 'has_3d': has_3d, 'nick': sheet['nick'], 'name': name,
                          'labels': {'parts': labels, 'assemblies': assemblies, 'families': [], 'order': []},
                          'variant': sid, 'variant_name': sheet['nick'], 'skin_id': skin,
                          'swatches': colors, 'group': series or type_de,
                          'note': f"{spec['dimensions_m']['with_sight']['length'] * 1000:.0f} mm",
                          'type_num': sheet['number'], 'type_de': type_de, 'type_en': '', 'family': family,
                          'line': line, 'line_name': line_name})
        elif spec.get('format') == ROBOT_FORMAT:
            spec = robot_spec(spec)
            found.append({'id': sid, 'kind': 'robot', 'name': spec['name_de'], 'has_3d': has_3d, 'labels': part_labels(spec),
                          'line': spec['line'], 'letter': spec.get('line_info', {}).get('letter', ''), 'skin_id': spec['skin'],
                          'swatches': swatches(spec['skin'], palettes), 'skin': spec.get('skin_de', spec['skin']), 'dimensions_mm': spec['dimensions_mm'],
                          'parts': count(spec['parts']), 'assemblies': spec['assemblies'], 'groups': spec['groups'],
                          'variants': [v for v in spec.get('variants', []) if v['letter'] != 'A']})     # 0.14: Wahl je Einzelteil, nur Abwandlungen
    weapons = sorted((i for i in found if i['kind'] == 'weapon'), key=weapon_order)   # Reihenfolge der Waffenseite, auch fürs Blättern in 3D
    return weapons + sorted((i for i in found if i['kind'] == 'robot'), key=lambda i: (i['letter'] or '~', i['line'], i['id']))


def page(title: str, current: str, main: str, *, scripts: tuple = ('site.js',), footer: str = '') -> str:
    links = ''.join(f'<a href="{href}"{" aria-current=page" if key == current else ""}>{label}</a>' for href, label, key in NAV)
    tags = ''.join(f'<script defer src="web/{name}"></script>' for name in scripts)
    return ('<!doctype html><html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(title)} · Formgen 2</title><link rel="stylesheet" href="web/site.css">'
            f'<nav class="bar" aria-label="Hauptnavigation"><a class="brand" href="index.html">FORMGEN <small>02</small></a>{links}</nav>'
            f'{main}<footer>{footer}</footer>{tags}</html>')


def shot(item: dict) -> str:
    sid = esc(item['id'])
    return f'<a class="shot" href="sheets/{sid}.dc.html"><img src="previews/{sid}.webp" alt="{esc(item["name"])}" loading="lazy"></a>'


def actions(item: dict) -> str:
    sid = esc(item['id'])
    three = f'<a href="3d.html?id={sid}">3D und Markierung</a>' if item['has_3d'] else '<span>3D fehlt</span>'
    return f'<p class="actions"><a href="sheets/{sid}.dc.html">Blatt</a>{three}</p>'


def start_page(items: list[dict]) -> str:
    weapons = [i for i in items if i['kind'] == 'weapon']
    robots = [i for i in items if i['kind'] == 'robot']
    variants = len({i['variant'] for i in weapons})

    def door(href, title, text, sample):
        image = f'<img src="previews/{esc(sample["id"])}.webp" alt="" loading="lazy">' if sample else '<div class="empty"></div>'
        return f'<a class="door" href="{href}">{image}<div><b>{title}</b><span>{text}</span></div></a>'
    robot_text = f"{len(robots)} Roboter · {len({i['line'] for i in robots})} Linien" if robots else 'Noch kein Roboter gebaut'
    return page('Start', 'start', '<header><h1>Bibliothek</h1><p>Konzeptblätter, Modelle in 3D und Änderungswünsche direkt am Modell.</p></header>'
                '<main class="doors">' +
                door('waffen.html', 'Waffen', f'{len(weapons)} Blätter · {variants} Varianten', weapons[0] if weapons else None) +
                door('roboter.html', 'Roboter', robot_text, robots[0] if robots else None) + '</main>',
                footer='Läuft lokal ohne Netz. Maße und Herkunft stehen in Blatt und Spec.')


def dots(item: dict, label: str = 'Farben des Skins') -> str:
    colors = ''.join(f'<i style="background:{esc(c)}" title="{esc(c)}"></i>' for c in item.get('swatches', []))
    return f'<p class="swatches" aria-label="{label}">{colors}</p>' if colors else ''


def weapon_category(num: str) -> tuple[int, str, str]:
    return next(((n, key, name) for n, (key, name, nums) in enumerate(CATEGORIES) if num in nums), (len(CATEGORIES), 'weitere', 'Weitere'))


def weapon_order(item: dict) -> tuple:
    """Kategorie, Waffenart, Familie, Linie: die Reihenfolge der Waffenseite."""
    return (weapon_category(item['type_num'])[0], item['type_num'], FAMILIES.get(item['family'], ('', 9))[1], item['line'], item['id'])


def series_order(item: dict) -> tuple:
    """Serienansicht: Familie, Linie, dann wie die Waffenartansicht."""
    return (FAMILIES.get(item['family'], ('', 9))[1], item['line'], *weapon_order(item))


def weapons_page(items: list[dict]) -> str:
    """Waffen nach Waffenart (Kategorie → Art) oder nach Serie (Familie → Linie); Filter in web/site.js."""
    weapons = sorted((i for i in items if i['kind'] == 'weapon'), key=weapon_order)
    types, lines, cats, by_line = {}, {}, {}, {}
    for item in weapons:
        types.setdefault(item['type_num'], []).append(item)
        lines.setdefault(item['family'], {}).setdefault(item['line'], item['line_name'])
        cats.setdefault(weapon_category(item['type_num'])[1:], []).append(item['type_num'])
    for item in sorted(weapons, key=series_order):
        by_line.setdefault(item['line'], []).append(item)
    type_de = {num: next(i['type_de'] for i in entries) for num, entries in types.items()}
    type_en = {num: next((i['type_en'] for i in entries if i['type_en']), '') for num, entries in types.items()}
    family_name = lambda f: FAMILIES.get(f, (f, 9))[0]
    families = sorted(lines, key=lambda f: FAMILIES.get(f, ('', 9))[1])

    def card(i):
        key = weapon_category(i['type_num'])[1]
        find = ' '.join(filter(None, (i['type_de'], i['type_en'], family_name(i['family']), i['line_name'], i.get('nick', ''))))
        return (f'<article class="card" data-id="{esc(i["id"])}" data-variant="{esc(i["variant"])}" data-family="{esc(i["family"])}" data-line="{esc(i["line"])}" data-cat="{esc(key)}" '
                f'data-find="{esc(find)}">{shot(i)}<div><p class="tag"><b>{esc(i["id"])}</b><small>{esc(family_name(i["family"]))} · {esc(i["line_name"])}</small></p>'
                f'<span>{esc(i["name"])}</span><em>{esc(i["note"])}</em>{dots(i)}{actions(i)}</div></article>')

    def shelf(view, label, unit, groups, hidden=False):
        """groups: (Anker, Titel, [(Anker, Titel, Untertitel, Blätter)]) → Inhaltsleiste und Abschnitte einer Ansicht.
        Karten stehen nur in der sichtbaren Ansicht; data-ids trägt die Reihenfolge, site.js hängt die Karten beim Umschalten um."""
        sections, toc = [], []
        for gid, name, blocks in groups:
            body = ''.join(f'<details class="type" id="{esc(bid)}" open><summary><span>{esc(title)}</span>'
                           f'<small>{esc(sub)}<span data-n>{len(entries)}</span> Blätter</small></summary>'
                           f'<div class="grid" data-ids="{esc(" ".join(i["id"] for i in entries))}">{"" if hidden else "".join(card(i) for i in entries)}</div></details>' for bid, title, sub, entries in blocks)
            links = ''.join(f'<li><a href="#{esc(bid)}">{esc(title)} <small data-n>{len(entries)}</small></a></li>' for bid, title, _, entries in blocks)
            sections.append(f'<section class="cat" id="{esc(gid)}"><h2>{esc(name)}<small><span data-n>{sum(len(b[3]) for b in blocks)}</span> Blätter · '
                            f'<span data-t>{len(blocks)}</span> {unit}</small></h2>{body}</section>')
            toc.append(f'<li data-group="{esc(gid)}"><a href="#{esc(gid)}"><b>{esc(name)}</b></a><ul>{links}</ul></li>')
        return (f'<div class="library" data-view="{view}"{" hidden" if hidden else ""}><nav class="toc" aria-label="{label}"><ul>{"".join(toc)}</ul></nav>'
                f'<main>{"".join(sections)}<p class="note" data-empty hidden>Kein Blatt passt zu diesem Filter.</p></main></div>')

    by_type = [(f'kat-{key}', name, [(f'typ-{n}', type_de[n], f'{type_en[n]} · ' if type_en[n] else '', types[n]) for n in dict.fromkeys(nums)])
               for (key, name), nums in cats.items()]
    by_series = [(f'serie-{f}', family_name(f), [(f'linie-{k}', v, '', by_line[k]) for k, v in sorted(lines[f].items())]) for f in families]
    views = ('<div class="chips cats views" role="group" aria-label="Ordnen nach">'
             '<button type="button" data-view-chip="art" aria-pressed="true">Nach Waffenart</button>'
             '<button type="button" data-view-chip="serie" aria-pressed="false">Nach Serie</button></div>')
    cat_chips = '<button type="button" data-cat-chip="" aria-pressed="true">Alle Kategorien</button>' + ''.join(
        f'<button type="button" data-cat-chip="{esc(key)}" aria-pressed="false">{esc(name)} <small>{sum(len(types[n]) for n in dict.fromkeys(nums))}</small></button>'
        for (key, name), nums in cats.items())
    family_chips = '<button type="button" data-family-chip="" aria-pressed="true">Alle Serien</button>' + ''.join(
        f'<button type="button" data-family-chip="{esc(f)}" aria-pressed="false">{esc(family_name(f))} <small>{sum(1 for i in weapons if i["family"] == f)}</small></button>'
        for f in families)
    line_options = '<option value="">alle Linien</option>' + ''.join(
        f'<optgroup label="{esc(family_name(f))}">' + ''.join(f'<option value="{esc(k)}">{esc(v)}</option>' for k, v in sorted(lines[f].items())) + '</optgroup>'
        for f in families)
    tools = ('<div class="tools"><input type="search" aria-label="Blätter filtern" placeholder="Name, Waffenart, Serie, Linie oder Kennung …">'
             f'<select aria-label="Linie" data-filter="line">{line_options}</select></div>{views}'
             f'<div class="chips cats" role="group" aria-label="Kategorie">{cat_chips}</div>'
             f'<div class="chips cats" role="group" aria-label="Serie">{family_chips}</div>'
             f'<p class="count" data-count>{len(weapons)} von {len(weapons)} Blättern</p>')
    return page('Waffen', 'waffen', f'<header><h1>Waffen</h1><p>{len(weapons)} Konzeptblätter in {len(cats)} Kategorien und {len(types)} Waffenarten, '
                f'aus {len(lines)} Serien mit {sum(len(v) for v in lines.values())} Linien.</p>{tools}</header>'
                f'<div data-weapons>{shelf("art", "Waffenarten", "Waffenarten", by_type)}{shelf("serie", "Serien", "Linien", by_series, hidden=True)}</div>',
                footer='Maße, Herkunft (BALLON-Commit und Quellhash) und Generatorschritte stehen in Blatt und Spec.')


def robots_page(items: list[dict]) -> str:
    robots = [i for i in items if i['kind'] == 'robot']
    lines = {}
    for item in robots:
        lines.setdefault(item['line'], []).append(item)
    sections = []
    letters = {i['line']: i.get('letter', '') for i in robots}
    for line, entries in lines.items():
        cards = []
        for item in entries:
            sid, size = esc(item['id']), item['dimensions_mm']
            facts = [('Höhe', f"{size['height']:.0f} mm"), ('Breite', f"{size['width']:.0f} mm"), ('Tiefe', f"{size['depth']:.0f} mm"),
                     ('Bauteile', str(item['parts'])), ('Baugruppen', str(len(item.get('groups', [])))), ('Einzelteile', str(len(item['assemblies']))), ('Skin', item['skin'])]
            def chips(entries):
                return ''.join((f'<li><a href="3d.html?id={sid}&amp;baugruppe={esc(a["id"])}">{esc(a["de"])}</a></li>' if item['has_3d']
                                else f'<li><span>{esc(a["de"])}</span></li>') for a in entries)
            levels = (f'<h3>Baugruppen</h3><ul class="chips">{chips(item["groups"])}</ul>' if item.get('groups') else '') + \
                     f'<h3>Einzelteile</h3><ul class="chips">{chips(item["assemblies"])}</ul>'
            if item.get('variants'):     # 0.14: Varianten aus dem Baukasten, Idee als Tooltip
                levels += '<h3>Varianten je Einzelteil</h3><ul class="chips">' + ''.join(
                    f'<li><span title="{esc(v["idea"])}">{esc(v["id"])} · {esc(v["name"])}</span></li>' for v in item['variants']) + '</ul>'
            cards.append(f'<article class="robot" data-variant="{esc(item.get("letter", ""))}">{shot(item)}<div><b>{sid}</b><h3>{esc(item["name"])}</h3><dl>' +
                         ''.join(f'<div><dt>{k}</dt><dd>{esc(str(v))}</dd></div>' for k, v in facts) + f'</dl>{dots(item)}{actions(item)}</div>'
                         f'<section class="parts">{levels}</section></article>')
        sections.append(f'<section><h2>Linie {esc(line.title())}<small>{len(entries)} Roboter</small></h2><div class="robots">{"".join(cards)}</div></section>')
    body = ''.join(sections) or '<p class="note">Noch kein Roboter gebaut.</p>'
    options = '<option value="">alle Linien</option>' + ''.join(
        f'<option value="{esc(letters[line])}">{esc(letters[line])} · {esc(line.title())}</option>' for line in lines if letters[line])
    tools = ('<div class="tools"><input type="search" aria-label="Roboter filtern" placeholder="Name, Kennung oder Skin …">'
             f'<select aria-label="Linie">{options}</select></div>') if len(lines) > 1 else ''
    return page('Roboter', 'roboter', f'<header><h1>Roboter</h1><p>Roboter nach Linien: {len(robots)} Blätter in {len(lines)} Linien.</p>{tools}</header><main>{body}</main>',
                footer='Baugruppen und Einzelteile öffnen die 3D-Ansicht nur mit dieser Auswahl.')


ICONS = {'orbit': '<path d="M3 11c0-3 4-5 9-5s9 2 9 5-4 5-9 5"/><path d="m5 7-2 4 4 1"/><circle cx="12" cy="11" r="2"/>',
         'point': '<circle cx="12" cy="12" r="4"/><path d="M12 2v4m0 12v4M2 12h4m12 0h4"/>',
         'line': '<path d="m5 18 13-13"/><circle cx="4" cy="19" r="2"/><circle cx="19" cy="4" r="2"/>',
         'brush': '<path d="m9 13 9-10c2-2 4 0 2 2l-9 11M10 14c-5-3-6 1-6 4 0 2-2 2-2 2 7 2 12-2 8-6Z"/>',
         'undo': '<path d="m8 5-6 5 6 5M3 10h10c5 0 7 3 7 8"/>', 'redo': '<path d="m16 5 6 5-6 5m5-5H11c-5 0-7 3-7 8"/>'}


def tool(key: str, label: str, attrs: str) -> str:
    icon = (f'<svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[key]}</svg>')
    return f'<button type="button" {attrs} disabled>{icon} {label}</button>'


def model_page() -> str:
    tools = ''.join(tool(k, label, f'data-tool="{k}" aria-pressed="false"')
                    for k, label in (('orbit', 'Drehen'), ('point', 'Punkt'), ('line', 'Strich'), ('brush', 'Pinsel')))
    tools += tool('undo', 'Rückgängig', 'data-undo title="Rückgängig (Strg/⌘ Z)"')
    tools += tool('redo', 'Wiederholen', 'data-redo title="Wiederholen (Strg/⌘ Umschalt Z)"')
    panel = ('<aside data-annotation><div class="fg-tools" role="group" aria-label="Markierungswerkzeuge">' + tools + '</div>'
             '<label data-size hidden>Pinselbreite <input data-width type="range" min="2" max="60" step="1"><output></output></label>'
             '<p class="state"><span data-count></span> · <span role="status" aria-live="polite"></span></p>'
             '<button type="button" data-open>Datei öffnen …</button><input type="file" data-file accept=".json,application/json" hidden>'
             '<div data-editor hidden><label>Markierungen<select data-list size="4"></select></label>'
             '<label>Kommentar zur Auswahl<textarea data-note rows="2"></textarea></label>'
             '<button type="button" data-remove>Auswahl entfernen</button>'
             '<label>Gemeinsamer Änderungswunsch<textarea data-global rows="2"></textarea></label>'
             '<button type="button" data-export disabled>Änderungsdatei speichern</button></div></aside>')
    guide = ('<div data-guide hidden><svg width="100%" height="100%"><line stroke="#ff652a" stroke-width="3" stroke-dasharray="6 4"/></svg></div>')
    main = ('<main class="model"><header class="model-head"><div><b data-id></b><h1 data-name>3D-Ansicht</h1></div>'
            '<nav class="actions" aria-label="Blatt"><a data-prev hidden>← Vorheriges</a><a data-next hidden>Nächstes →</a><a data-sheet hidden>Blatt</a></nav></header>'
            '<p id="error" class="note" hidden></p><div class="workspace" data-workspace hidden><div>'
            f'<div class="stage" data-orbit>{guide}</div><div class="stage-foot"><small>Mausrad gedrückt ziehen: drehen · mit Umschalt: verschieben · '
            'Scrollen: zoomen</small><label data-view hidden>Ansicht <select data-assembly></select></label>'
            '<label data-skin hidden>Skin <select data-skin-select></select></label>'
            '<button type="button" data-reload hidden>Nachladen</button><span data-charge role="status" hidden></span>'
            '<button type="button" data-reset disabled>Ansicht zurücksetzen</button></div></div>' + panel + '</div></main>')
    license_link = f'<a href="web/{THREE["license_file"]}">Three.js {THREE["version"]} (MIT)</a>'
    return page('3D-Ansicht', 'modell', main, footer=f'Änderungsdateien: Format formgen/change-request. {license_link}',
                scripts=(THREE['file'], 'change-request.js', 'catalog.js', 'markierung.js', 'viewer3d.js'))


def catalog_js(items: list[dict]) -> str:
    rows = [{k: i[k] for k in ('id', 'kind', 'name', 'has_3d', 'skin_id') if k in i} for i in items]
    return 'window.formgenCatalog=' + json.dumps({'items': rows, 'skins': skin_palettes()}, ensure_ascii=False, separators=(',', ':')) + ';\n'


def render_page(artifact: Artifact) -> str:
    items = artifact.inputs['items']
    return {'start': start_page, 'waffen': weapons_page, 'roboter': robots_page,
            'modell': lambda _: model_page(), 'catalog': catalog_js}[artifact.params['page']](items)


def copy_file(artifact: Artifact) -> bytes:
    return Path(artifact.inputs['path']).read_bytes()


def render_model(artifact: Artifact) -> str:
    raw = Path(artifact.inputs['glb']).read_bytes()
    sid = artifact.model_id
    meta = {'id': sid, 'asset': f'{sid}.glb', 'asset_sha256': hashlib.sha256(raw).hexdigest(), 'labels': artifact.inputs['labels']}
    return 'window.formgenModel=' + json.dumps({**meta, 'glb': base64.b64encode(raw).decode('ascii')}, ensure_ascii=False) + ';\n'


def artifacts(out) -> list[Artifact]:
    out = Path(out)
    found = collect(out)
    versions = {'VIEWER': VIEWER, 'SITE': SITE}
    source = hashlib.sha256(canonical({'items': found, 'skins': skin_palettes()})).hexdigest()
    code = file_hash(Path(__file__))
    plan = [Artifact('SITE', 'viewer', source, {'page': key, 'code': code}, versions, name, 'formgen.web.site:render_page', {'items': found})
            for name, key in PAGES.items()]
    plan.append(Artifact('SITE', 'viewer', source, {'page': 'catalog', 'code': code}, versions, 'web/catalog.js',
                         'formgen.web.site:render_page', {'items': found}))
    for name, relative in WEB_FILES.items():
        path = HERE/relative
        plan.append(Artifact('SITE', 'web', file_hash(path), {'file': name}, versions, f'web/{name}', 'formgen.web.site:copy_file', {'path': str(path)}))
    for item in found:
        if item['has_3d']:
            glb = out/'assets'/f"{item['id']}.glb"
            key = hashlib.sha256(canonical({'glb': file_hash(glb), 'labels': item['labels']})).hexdigest()
            plan.append(Artifact(item['id'], 'models3d', key, {}, versions, f"models3d/{item['id']}.js", 'formgen.web.site:render_model',
                                 {'glb': str(glb), 'labels': item['labels']}))
    return plan


def build(out, cache, force: bool = False):
    return run_artifacts(artifacts(out), Path(out), Path(cache), force=force)
