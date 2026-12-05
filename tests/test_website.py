"""Website unter out/: Seiten, Artefakte, 3D-Daten, Three.js-Vendoring und Release."""
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock
import zipfile

from formgen import build, pipeline, release_assets, viewer, wspec
from formgen.web import site
from formgen.web.vendor import pack_three

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT/'formgen/web'
GLB = b'glTF-Attrappe'


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data if isinstance(data, bytes) else data.encode('utf-8'))


def weapon(sid, letter, name):
    return {'format': wspec.FORMAT, 'format_version': wspec.FORMAT_VERSION, 'id': sid, 'name_de': f'Gewehr · {name}',
            'type': {'num': sid[2:], 'type_de': 'Automatikgewehr', 'type_en': 'Auto Rifle'}, 'variant': {'letter': letter, 'name': name},
            'dimensions_mm': {'length': 915.0}, 'parts': [{'id': 'upper', 'name_de': 'Oberes Gehäuse'}],
            'assemblies': [{'id': 'receiver', 'de': 'Hauptgehäuse'}]}


def robot(**change):
    return {'format': site.ROBOT_FORMAT, 'version': 1, 'id': 'RA01', 'name_de': 'RoboterBasic-01', 'kind': 'robot', 'groups': [{'id': 'torso', 'de': 'Rumpf'}], 'line': 'basic',
            'skin': 'Weiß-Graphit', 'dimensions_mm': {'height': 1820.0, 'width': 760.0, 'depth': 520.0}, 'parts': 424,
            'assemblies': [{'id': 'head', 'de': 'Kopf'}, {'id': 'torso', 'de': 'Brustkorb'}], **change}


def sheet(out, sid, spec, glb=True):
    write(out/f'sheets/{sid}.dc.html', '<h1>Blatt</h1>')
    write(out/f'previews/{sid}.webp', b'webp')
    write(out/f'specs/{sid}.spec.json', json.dumps(spec))
    write(out/f'prompts/{sid}.prompts.json', json.dumps({'format': 'cubeescape-formgen/prompts'}))
    if glb:
        write(out/f'assets/{sid}.glb', GLB + sid.encode())


class Fixture(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix='formgen-web-')
        self.addCleanup(directory.cleanup)
        patcher = mock.patch.object(wspec, 'migrate', lambda doc: doc)   # Schema prüft tests/test_pipeline.py
        patcher.start()
        self.addCleanup(patcher.stop)
        self.path = Path(directory.name)
        self.out, self.cache = self.path/'out', self.path/'cache'
        sheet(self.out, 'BA01', weapon('BA01', 'A', 'Baseline'))
        sheet(self.out, 'BB01', weapon('BB01', 'B', 'Long Reach'), glb=False)
        sheet(self.out, 'RA01', robot())
        for legacy, spec in (('R01', {'format': 'cubeescape-formgen/figure-spec'}), ('KG02', {'format': 'cubeescape-design/weapon-spec'})):
            sheet(self.out, legacy, spec)
        write(self.out/'sheets/W01.dc.html', 'ohne Spec')
        write(self.out/'previews/W01.webp', b'webp')

    def page(self, name):
        return (self.out/name).read_text(encoding='utf-8')


class PagesTests(Fixture):
    def test_navigation_and_separate_pages(self):
        viewer.build(self.out, self.cache)
        for name in ('index.html', 'waffen.html', 'roboter.html', '3d.html'):
            text = self.page(name)
            self.assertIn('aria-label="Hauptnavigation"', text)
            for href in ('index.html', 'waffen.html', 'roboter.html'):
                self.assertIn(f'href="{href}"', text)
        self.assertIn('aria-current=page>Waffen', self.page('waffen.html'))
        self.assertIn('BA01', self.page('waffen.html'))
        self.assertNotIn('RA01', self.page('waffen.html'))
        self.assertIn('RA01', self.page('roboter.html'))
        self.assertNotIn('BA01', self.page('roboter.html'))

    def test_cards_link_sheet_and_3d_only_when_the_model_exists(self):
        viewer.build(self.out, self.cache)
        text = self.page('waffen.html')
        self.assertIn('href="sheets/BA01.dc.html"', text)
        self.assertIn('href="3d.html?id=BA01"', text)
        self.assertIn('href="sheets/BB01.dc.html"', text)
        self.assertNotIn('3d.html?id=BB01', text)
        self.assertIn('3D fehlt', text)

    def test_robot_page_lists_line_and_assemblies(self):
        viewer.build(self.out, self.cache)
        text = self.page('roboter.html')
        self.assertIn('Linie Basic', text)
        self.assertIn('1820 mm', text)
        self.assertIn('Kopf', text)
        self.assertIn('3d.html?id=RA01&amp;baugruppe=torso', text)

    def test_robot_page_shows_chosen_variants_only(self):
        """0.14: Varianten je Einzelteil aus der Spec erscheinen auf der Karte, Grundformen nicht; ohne Feld bleibt die Karte wie zuvor."""
        variants = [dict(id='SH-C', letter='C', name='Compact Cap', idea='kompakte Kappe'), dict(id='FT-A', letter='A', name='Basic', idea='Grundform')]
        write(self.out/'specs/RA01.spec.json', json.dumps(robot(variants=variants)))
        viewer.build(self.out, self.cache)
        text = self.page('roboter.html')
        self.assertIn('SH-C · Compact Cap', text)
        self.assertIn('title="kompakte Kappe"', text)
        self.assertNotIn('FT-A', text)
        write(self.out/'specs/RA01.spec.json', json.dumps(robot()))
        viewer.build(self.out, self.cache)
        self.assertNotIn('Varianten je Einzelteil', self.page('roboter.html'))

    def test_robot_page_filters_lines_and_shows_skin_colors(self):
        sheet(self.out, 'RC01', robot(id='RC01', line='signal', skin='signal', skin_de='Signal', line_info={'letter': 'C', 'name': 'Signal'}))
        sheet(self.out, 'RA01', robot(line_info={'letter': 'A', 'name': 'Basic'}, skin='weiss_graphit', skin_de='Weiß-Graphit'))
        viewer.build(self.out, self.cache)
        text = self.page('roboter.html')
        self.assertLess(text.index('Linie Basic'), text.index('Linie Signal'))      # nach Kennbuchstabe, nicht nach Name
        self.assertIn('<option value="C">C · Signal</option>', text)
        self.assertIn('data-variant="C"', text)
        self.assertIn('class="swatches"', text)
        self.assertIn('background:#D8601F', text)         # Schale von Signal

    def test_weapon_cards_show_the_skin_colors_of_their_variant(self):
        sheet(self.out, 'BA01', {**weapon('BA01', 'A', 'Baseline'), 'variant': {'letter': 'A', 'name': 'Baseline', 'skin': 'polar'}})
        sheet(self.out, 'BB01', {**weapon('BB01', 'B', 'Long Reach'), 'variant': {'letter': 'B', 'name': 'Long Reach', 'skin': 'tarnung'}}, glb=False)
        viewer.build(self.out, self.cache)
        text = self.page('waffen.html')
        self.assertIn('background:#E8EBEE', text)                 # Schale von Polar
        self.assertEqual(text.count('class="swatches"'), 1)      # Tarnung ist eine Textur, kein Farbpunkt

    def test_catalog_carries_color_skins_for_the_3d_page(self):
        viewer.build(self.out, self.cache)
        data = json.loads(self.page('web/catalog.js').removeprefix('window.formgenCatalog=').removesuffix(';\n'))
        robot_ids = {s['id'] for s in data['skins']['robot']}
        weapon_ids = {s['id'] for s in data['skins']['weapon']}
        self.assertLessEqual({'weiss_graphit', 'nachtwache', 'signal', 'feldoliv', 'kobaltblau'}, robot_ids)
        self.assertTrue(robot_ids.isdisjoint(weapon_ids))
        self.assertNotIn('tarnung', weapon_ids)           # Textur-Skins sind keine reine Farbe
        for skin in data['skins']['robot'] + data['skins']['weapon']:
            self.assertTrue(all(re.fullmatch(r'#[0-9A-Fa-f]{6}', hex_) for hex_ in skin['roles'].values()), skin['id'])
            self.assertIn('shell', skin['roles'])
        self.assertIn('data-skin-select', self.page('3d.html'))

    def test_sheets_without_known_format_stay_out(self):
        self.assertEqual([i['id'] for i in viewer.items(self.out)], ['BA01', 'BB01', 'RA01'])
        viewer.build(self.out, self.cache)
        for name in ('index.html', 'waffen.html', 'roboter.html', 'web/catalog.js'):
            for legacy in ('R01', 'R02', 'W01', 'KG02', 'VS02'):
                self.assertNotIn(legacy, self.page(name))

    def test_robot_spec_with_unknown_version_or_gaps_fails(self):
        for spec in (robot(version=2), robot(kind='weapon'), {k: v for k, v in robot().items() if k != 'assemblies'}):
            write(self.out/'specs/RA01.spec.json', json.dumps(spec))
            with self.assertRaises(ValueError):
                viewer.items(self.out)

    def test_no_robot_yet_is_a_clean_state(self):
        (self.out/'specs/RA01.spec.json').unlink()
        viewer.build(self.out, self.cache)
        self.assertIn('Noch kein Roboter gebaut', self.page('roboter.html'))
        self.assertIn('Noch kein Roboter gebaut', self.page('index.html'))

    def test_page_scripts_exist_in_load_order(self):
        viewer.build(self.out, self.cache)
        scripts = re.findall(r'<script defer src="([^"]+)"', self.page('3d.html'))
        self.assertEqual(scripts, [f"web/{site.THREE['file']}", 'web/change-request.js', 'web/catalog.js', 'web/markierung.js', 'web/viewer3d.js'])
        self.assertNotIn('type="module"', self.page('3d.html'))
        for script in scripts:
            self.assertTrue((self.out/script).is_file(), script)


# Die gebaute 3D-Seite laeuft in der JavaScriptCore-Shell von macOS (kein Browser noetig); ohne jsc, etwa unter Linux, wird uebersprungen.
JSC = next((p for p in (shutil.which('jsc'), '/System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc')
            if p and os.access(p, os.X_OK)), None)
BROWSER = r'''
var window = globalThis;
globalThis.URLSearchParams = class {
  constructor(s) { this.m = new Map(String(s).replace(/^\?/, '').split('&').filter(Boolean)
    .map(p => p.split('=').map(x => decodeURIComponent(x.replace(/\+/g, ' '))))) }
  get(k) { return this.m.has(k) ? this.m.get(k) : null } set(k, v) { this.m.set(k, String(v)) } delete(k) { this.m.delete(k) }
  toString() { return [...this.m].map(([k, v]) => encodeURIComponent(k) + '=' + encodeURIComponent(v)).join('&') }
};
var location = {search: SEARCH, hash: ''};
var history = {replaceState(state, title, url) { location.search = url }};
var elements = {};
var document = {title: '', head: {append: script => script.onload()}, createElement: () => ({}),
  querySelector: s => elements[s] || (elements[s] = {hidden: true, append() {}, replaceChildren() {}, setAttribute() {}})};
var Option = function(text, value) { this.text = text; this.value = value };
var atob = () => '';
// Three.js, Renderer und Markierung: ein Proxy, der jeden Aufruf schluckt; die Seite soll nur Kopf, Skinwahl und Links bauen.
var any = new Proxy(function() {}, {get: (t, k) => k === 'then' ? undefined : k === 'isEmpty' ? () => false : k === Symbol.toPrimitive ? () => 1 : any,
  apply: () => any, construct: () => any, set: () => true});
var ResizeObserver = any;
window.FormgenThree = any;
window.formgenEnableAnnotation = () => {};
window.formgenModel = {id: ID, glb: '', labels: {assemblies: {}, order: []}};
'''
WOOD_FIXTURE = r'''
var texture = {name: 'Furnier'};
var woodMaterial = {uuid: 'test-shell', name: 'shell', color: any, map: texture, userData: {formgenWood: true}};
var woodObject = {isMesh: true, userData: {}, material: woodMaterial};
var woodRoot = {updateMatrixWorld() {}, traverse(fn) {fn(woodObject)}};
window.FormgenThree = {THREE: any, OrbitControls: any, RoomEnvironment: any,
  GLTFLoader: class {async parseAsync() {return {scene: woodRoot, parser: {associations: new Map(), json: {nodes: []}}, animations: []}}}};
'''
PAGER = r'''
drainMicrotasks();
var links = () => [elements['[data-prev]'].href, elements['[data-next]'].href];
var seen = {error: elements['#error'] ? elements['#error'].textContent : null, start: links()};
var select = elements['[data-skin-select]'];
select.value = SKIN; select.onchange(); seen.skin = links(); seen.search = location.search; seen.solid = woodMaterial.map === null;
select.value = ''; select.onchange(); seen.original = links(); seen.wood = woodMaterial.map === texture;
print(JSON.stringify(seen));
'''


@unittest.skipIf(JSC is None, 'jsc (JavaScriptCore) fehlt')
class PagingTests(Fixture):
    def test_skin_change_carries_into_prev_and_next_links(self):
        for sid, letter in (('BC01', 'C'), ('BD01', 'D')):
            sheet(self.out, sid, weapon(sid, letter, f'Linie {letter}'))
        viewer.build(self.out, self.cache)
        catalog = json.loads(self.page('web/catalog.js').removeprefix('window.formgenCatalog=').removesuffix(';\n'))
        skin = catalog['skins']['weapon'][0]['id']
        stub, pager = self.path/'browser.js', self.path/'pager.js'
        stub.write_text(f'var SEARCH = "?id=BC01", ID = "BC01", SKIN = {json.dumps(skin)};\n' + BROWSER + WOOD_FIXTURE, encoding='utf-8')
        pager.write_text(PAGER, encoding='utf-8')
        run = subprocess.run([JSC, str(stub), str(self.out/'web/catalog.js'), str(self.out/'web/viewer3d.js'), str(pager)],
                             capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr + run.stdout)
        seen = json.loads(run.stdout.strip().splitlines()[-1])
        self.assertIsNone(seen['error'])
        self.assertTrue(seen['solid'] and seen['wood'])
        self.assertEqual(seen['start'], ['3d.html?id=BA01', '3d.html?id=BD01'])
        self.assertEqual(seen['search'], f'?id=BC01&skin={skin}')
        self.assertEqual(seen['skin'], [f'3d.html?id=BA01&skin={skin}', f'3d.html?id=BD01&skin={skin}'])
        self.assertEqual(seen['original'], ['3d.html?id=BA01', '3d.html?id=BD01'])


class ArtifactTests(Fixture):
    def test_model_file_embeds_the_glb_and_names(self):
        viewer.build(self.out, self.cache)
        text = self.page('models3d/BA01.js')
        self.assertTrue(text.startswith('window.formgenModel={"id": "BA01",'))
        model = json.loads(text.removeprefix('window.formgenModel=').removesuffix(';\n'))
        raw = (self.out/'assets/BA01.glb').read_bytes()
        self.assertEqual(base64.b64decode(model['glb']), raw)
        self.assertEqual(model['asset_sha256'], hashlib.sha256(raw).hexdigest())
        self.assertEqual(model['labels']['parts']['upper'], 'Oberes Gehäuse')
        self.assertFalse((self.out/'models3d/BB01.js').exists())

    def test_second_run_builds_nothing_and_restores_a_missing_file(self):
        first = viewer.build(self.out, self.cache)
        self.assertTrue(all(r.built for r in first))
        self.assertFalse(any(r.built for r in viewer.build(self.out, self.cache)))
        (self.out/'models3d/BA01.js').unlink()
        (self.out/'web/site.css').unlink()
        again = viewer.build(self.out, self.cache)
        self.assertFalse(any(r.built for r in again))
        self.assertEqual({r.output for r in again if r.reason == 'restored_missing_output'}, {'models3d/BA01.js', 'web/site.css'})

    def test_changed_glb_rebuilds_only_its_model(self):
        viewer.build(self.out, self.cache)
        write(self.out/'assets/BA01.glb', GLB + b'neu')
        self.assertEqual([r.output for r in viewer.build(self.out, self.cache) if r.built], ['models3d/BA01.js'])

    def test_force_rebuilds_everything_and_versions_carry_site(self):
        viewer.build(self.out, self.cache)
        self.assertTrue(all(r.built for r in viewer.build(self.out, self.cache, force=True)))
        for artifact in site.artifacts(self.out):
            self.assertEqual(artifact.versions, {'VIEWER': site.VIEWER, 'SITE': site.SITE})

    def test_sheets_stay_untouched(self):
        before = (self.out/'sheets/BA01.dc.html').read_bytes()
        viewer.build(self.out, self.cache)
        self.assertEqual((self.out/'sheets/BA01.dc.html').read_bytes(), before)
        self.assertFalse(any(a.output.startswith('sheets/') for a in site.artifacts(self.out)))

    def test_image_stages_do_not_depend_on_the_website(self):
        for stage, rel in pipeline.CODE.items():
            if stage != 'viewer':
                names = build.source_hashes(ROOT/rel)
                self.assertFalse([n for n in names if '/formgen/web/' in n or n.endswith(('viewer.py', 'change_request.py'))], stage)


class SourceTests(unittest.TestCase):
    def test_sources_have_no_machine_paths_or_external_references(self):
        for path in sorted(WEB.rglob('*')):
            if path.is_file() and '__pycache__' not in path.parts and path.suffix in ('.js', '.css', '.py'):
                text = path.read_text(encoding='utf-8')
                for needle in ('cubeescape-critic', 'formgenv2-robot', '/Users/', 'node_modules'):
                    self.assertNotIn(needle, text, path.name)
        own = [WEB/n for n in ('site.css', 'site.js', 'viewer3d.js', 'markierung.js', 'change-request.js', 'site.py')]
        for path in own:
            self.assertNotRegex(path.read_text(encoding='utf-8'), r'https?://', path.name)

    def test_three_is_pinned_with_hash_license_and_origin(self):
        record = json.loads((WEB/'vendor/three.json').read_text(encoding='utf-8'))
        self.assertEqual((record['version'], record['revision'], record['license']), ('0.186.1', '186', 'MIT'))
        self.assertEqual(record['source'], 'https://registry.npmjs.org/three/-/three-0.186.1.tgz')
        self.assertEqual(record['npm_integrity'],
                         'sha512-blFeqb49wRCSGUGj7gtpfnSGHy2lwDk94RhUmS1c/hTby70kvChbWpkJ4Pm1390LqzzvTmzgXKHPEafJwCb8jA==')
        raw = (WEB/'vendor'/record['file']).read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), record['sha256'])
        self.assertEqual(len(raw), record['bytes'])
        license_text = (WEB/'vendor'/record['license_file']).read_bytes()
        self.assertEqual(hashlib.sha256(license_text).hexdigest(), record['license_sha256'])
        self.assertIn(b'The MIT License', license_text)
        self.assertLess(len(raw), 1_500_000)

    def test_three_pack_is_a_classic_script(self):
        text = (WEB/'vendor'/site.THREE['file']).read_text(encoding='utf-8')
        self.assertNotRegex(text, r'(?m)^(import|export)\b')
        self.assertIn('window.FormgenThree={THREE:M.three,GLTFLoader:', text)
        self.assertIn('three.js r186 (0.186.1)', text.splitlines()[0])

    def test_packer_keeps_literals_and_drops_comments(self):
        source = ("// weg\nconst a = 'x // bleibt', b = `  /* bleibt */\n  ${ 'y' }  `;\n/* weg */\n"
                  "const r = /\\/\\/[/]x/g, c = a / 2 / 3;\nreturn /'/.test( a );\n")
        result = pack_three.strip(source)
        self.assertEqual(result, "const a = 'x // bleibt',b = `  /* bleibt */\n  ${ 'y' }  `;\n"
                                 "const r = /\\/\\/[/]x/g,c = a / 2 / 3;\nreturn /'/.test(a);\n")

    def test_packer_turns_modules_into_functions(self):
        wrapped = pack_three.wrap("import { A, B as C } from 'three';\nclass D extends A {}\nconst e = C;\nexport { D, e as E };\n", 'k')
        self.assertIn('const{A,B:C}=M["three"];', wrapped)
        self.assertIn('M["k"]={D,E:e};', wrapped)
        with self.assertRaisesRegex(ValueError, 'Modulsyntax'):
            pack_three.wrap('export default 1;\n', 'k')


class ReleaseTests(Fixture):
    def prepare(self):
        for legacy in ('R01', 'KG02'):   # alte Formate stehen weder im Viewer noch im Standard-Release
            (self.out/f'sheets/{legacy}.dc.html').unlink()
        write(self.out/'assets/BB01.glb', GLB)
        viewer.build(self.out, self.cache)

    def test_volt_series_in_mixed_catalog_and_release(self):
        from formgen import geom, model, spec
        from formgen.models.weapons import volt01, volt02, volt03, volt04, volt05, volt06, volt07, volt08, volt09, volt10, volt11, volt12, volt13, volt14, volt15, volt16, volt17

        for sid, entry in (volt01.SHEETS | volt02.SHEETS | volt03.SHEETS | volt04.SHEETS | volt05.SHEETS | volt06.SHEETS | volt07.SHEETS | volt08.SHEETS | volt09.SHEETS | volt10.SHEETS | volt11.SHEETS | volt12.SHEETS | volt13.SHEETS | volt14.SHEETS | volt15.SHEETS | volt16.SHEETS | volt17.SHEETS).items():
            native = spec.build(geom.evaluate(model.normalize(entry.author(None))))
            sheet(self.out, sid, native, glb=False)
        self.prepare()
        catalog = site.collect(self.out)
        members = []
        for number in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17'):
            series = [row['id'] for row in catalog if row.get('group') == 'Volt-' + number]
            self.assertEqual(series, [letter + number for letter in 'KLMN'])
            members.extend(series)
        result = release_assets.package(self.out, self.path/'release')
        self.assertEqual(result['models'], sorted(['BA01', 'BB01', 'RA01', *members]))
        with zipfile.ZipFile(result['path']) as archive:
            for sid in members:
                self.assertEqual(json.loads(archive.read(f'specs/{sid}.spec.json'))['sheet']['id'], sid)

    def test_weapon_page_sorts_by_category_type_family_and_line(self):   # 0.60.1: auch Serienansicht
        from formgen import geom, model, spec
        from formgen.models.weapons import volt01, volt04

        for sid, entry in (volt01.SHEETS | volt04.SHEETS).items():
            sheet(self.out, sid, spec.build(geom.evaluate(model.normalize(entry.author(None)))), glb=False)
        hand = {**weapon('BA04', 'A', 'Baseline'), 'type': {'num': '04', 'type_de': 'Handfeuerwaffe', 'type_en': 'Hand Cannon'}}
        sheet(self.out, 'BA04', hand)
        self.prepare()
        weapons = [i for i in site.collect(self.out) if i['kind'] == 'weapon']
        self.assertEqual([i['id'] for i in weapons], ['BA01', 'BB01', 'K01', 'L01', 'M01', 'N01', 'BA04', 'K04', 'L04', 'M04', 'N04'])
        self.assertEqual({i['line'] for i in weapons if i['family'] == 'volt'}, {'volt-K', 'volt-L', 'volt-M', 'volt-N'})   # K trägt keine sheet.variant
        self.assertEqual({i['id']: i['name'] for i in weapons if i['id'] in ('K01', 'N04')}, {'K01': 'Automatikgewehr · Service', 'N04': 'Handfeuerwaffe · Field'})   # Waffentyp statt Volt-Nummer
        text = self.page('waffen.html')
        self.assertLess(text.index('id="kat-gewehre"'), text.index('id="typ-01"'))
        self.assertLess(text.index('id="typ-01"'), text.index('id="kat-handwaffen"'))
        self.assertLess(text.index('id="kat-handwaffen"'), text.index('id="typ-04"'))
        self.assertNotIn('kat-energie', text)                                   # leere Kategorien fehlen
        self.assertIn('data-cat-chip="handwaffen"', text)
        self.assertIn('<button type="button" data-family-chip="volt" aria-pressed="false">VOLT-Serie <small>8</small></button>', text)
        self.assertEqual(text.count('<option value="volt-K">'), 1)
        self.assertRegex(text, r'<article class="card" data-id="K04" data-variant="K04" data-family="volt" data-line="volt-K" data-cat="handwaffen" ')
        self.assertIn('<span>Handfeuerwaffe · Service</span>', text)
        self.assertIn('Volt-04 Service', text)                                   # alter Name bleibt suchbar
        self.assertEqual(text.count('<article class="card"'), len(weapons))               # Karten nur einmal, auch mit Serienansicht
        series = text[text.index('data-view="serie" hidden'):]
        self.assertLess(series.index('id="serie-basic"'), series.index('id="linie-basic-A"'))
        self.assertLess(series.index('id="linie-basic-B"'), series.index('id="serie-volt"'))
        self.assertIn('id="linie-volt-K" open><summary><span>K · Service</span>', series)
        self.assertEqual({i['line_name'] for i in weapons}, {'A · Baseline', 'B · Long Reach', 'K · Service', 'L · Patrol', 'M · Ranger', 'N · Field'})
        self.assertEqual(re.findall(r'data-ids="([^"]*)"', series), ['BA01 BA04', 'BB01', 'K01 K04', 'L01 L04', 'M01 M04', 'N01 N04'])
        self.assertEqual([i['id'] for i in json.loads(self.page('web/catalog.js').removeprefix('window.formgenCatalog=').removesuffix(';\n'))['items']
                          if i['kind'] == 'weapon'], [i['id'] for i in weapons])   # 3D blättert in der Reihenfolge der Seite

    def test_extended_sheets_form_their_own_series(self):   # 0.61 Showcase
        from formgen import ballon, geom, model, spec
        from formgen.models.weapons.authored import AUTHORED
        try:
            snap = ballon.snapshot()
        except ballon.BallonError as error:
            self.skipTest(str(error))
        for sid in ('EA04', 'EB04'):
            sheet(self.out, sid, spec.build(geom.evaluate(model.normalize(AUTHORED[sid].author(snap)))), glb=False)
        hand = {**weapon('BA04', 'A', 'Baseline'), 'type': {'num': '04', 'type_de': 'Handfeuerwaffe', 'type_en': 'Hand Cannon'}}
        sheet(self.out, 'BA04', hand)
        self.prepare()
        weapons = {i['id']: i for i in site.collect(self.out) if i['kind'] == 'weapon'}
        self.assertEqual([s for s in weapons if s.endswith('04')], ['BA04', 'EA04', 'EB04'])     # BASIC, dann EXTENDED
        self.assertEqual({k: weapons['EB04'][k] for k in ('family', 'line', 'line_name', 'name', 'skin_id', 'type_num')},
                         {'family': 'extended', 'line': 'extended-B', 'line_name': 'B · Plumb Line', 'name': 'Handfeuerwaffe · Plumb Line',
                          'skin_id': 'titan', 'type_num': '04'})
        self.assertEqual((weapons['EA04']['line_name'], weapons['EA04']['name']), ('A · Grundform', 'Handfeuerwaffe · Grundform'))
        self.assertEqual(weapons['EB04']['nick'], 'Sledge Plumb Line')                              # Modellname bleibt suchbar
        text = self.page('waffen.html')
        self.assertIn('data-family-chip="extended" aria-pressed="false">EXTENDED-Serie <small>2</small>', text)
        self.assertIn('<optgroup label="EXTENDED-Serie"><option value="extended-A">A · Grundform</option><option value="extended-B">B · Plumb Line</option>', text)
        series = text[text.index('data-view="serie" hidden'):]
        self.assertLess(series.index('id="serie-basic"'), series.index('id="serie-extended"'))
        self.assertIn('id="linie-extended-B" open><summary><span>B · Plumb Line</span>', series)

    def test_swift_selection_is_visible_as_one_family(self):
        from formgen.models.weapons.swift_series import SHEETS

        # Die veröffentlichten Specs gehören zum Git-Stand und sind die Eingabe des Viewers.
        for sid, source in SHEETS.items():
            published_spec = ROOT/'out/specs'/f'{sid}.spec.json'
            document = json.loads(published_spec.read_bytes())
            author = source.author(None)
            with self.subTest(sheet=sid):
                self.assertEqual(document['sheet']['nick'], author['INFO']['nick'])
                self.assertEqual(document['source']['sha256'], build.file_hash(source.source_path))
                self.assertCountEqual([p['source_id'] for p in document['parts']],
                                      [p['id'] for p in author['PARTS']])
            sheet(self.out, sid, document)
        self.prepare()
        items = [item for item in site.collect(self.out) if item.get('family') == 'swift']
        ordered_ids = [f'S{line}{number}' for _, _, numbers in site.CATEGORIES
                       for number in numbers for line in 'ABCDEFGHJKLM']
        self.assertEqual([item['id'] for item in items], ordered_ids)
        self.assertCountEqual(ordered_ids, SHEETS)
        self.assertEqual(items[4]['swatches'][0], '#B07A4D')
        for item in items:
            self.assertEqual(item['line_name'], item['id'][1] + ' · ' + item['nick'].split('-', 1)[1])
        prefixes = (
            'Impulsgewehr · Echo-', 'Scout-Gewehr · Bacon-', 'Revolver · Knell-', 'Pistole · Wisp-',
            'Maschinenpistole · Staccato-', 'Bogen · Yew-', 'Schrotflinte · Thunderclap-',
            'Scharfschützengewehr · Farwatch-', 'Fusionsgewehr · Kiln-', 'Lineares Fusionsgewehr · Sunspike-',
            'Spurgewehr · Afterglow-', 'Granatwerfer · Tumbler-', 'Raketenwerfer · Comet-',
            'Maschinengewehr · Drumroll-', 'Schwert · Gloaming-', 'Glefe · Pennant-',
        )
        for index, prefix in enumerate(prefixes, start=2):
            number = f'{index:02}'
            children = [item for item in items if item['type_num'] == number]
            for parent, child in zip(items[:12], children, strict=True):
                self.assertEqual(child['line'], parent['line'])
                self.assertEqual(child['name'], prefix + parent['nick'].removeprefix('Swift-'))
                self.assertEqual(child['skin_id'], parent['skin_id'])
        self.assertIn('data-family-chip="swift" aria-pressed="false">SWIFT-Serie <small>204</small>', self.page('waffen.html'))

    def test_every_series_follows_one_naming_standard(self):   # Nutzer 29.11.2026: „alles auf einen Standard ziehen“
        self.assertEqual([name for name, _ in sorted(site.FAMILIES.values(), key=lambda f: f[1])],
                         ['BASIC-Serie', 'EXTENDED-Serie', 'VOLT-Serie', 'SWIFT-Serie', 'ZERO-Serie', 'DAVINCI-Serie', 'KIT-Serie'])
        for name, _ in site.FAMILIES.values():
            self.assertRegex(name, r'^[A-Z]+-Serie$')

    def test_hidden_kit_model_is_neither_on_the_page_nor_in_the_release(self):   # 0.61: VA01 „kann praktisch weg“
        sheet(self.out, 'VA01', {'format': 'cubeescape-design/weapon-spec', 'sheet': {'id': 'VA01'}}, glb=False)
        self.prepare()
        self.assertNotIn('VA01', [i['id'] for i in site.collect(self.out)])
        self.assertNotIn('VA01', self.page('waffen.html'))
        self.assertNotIn('VA01', release_assets._default_ids(self.out))
        self.assertEqual(release_assets.package(self.out, self.path/'release')['models'], ['BA01', 'BB01', 'RA01'])
        for spec in (self.out/'specs').glob('*.spec.json'):          # Rückfall ohne aktuelle Specs: VA01 bleibt trotzdem draußen
            if spec.name != 'VA01.spec.json':
                spec.unlink()
        self.assertEqual(release_assets._default_ids(self.out), [])

    def test_main_zip_follows_the_pages_without_3d_data(self):
        self.prepare()
        result = release_assets.package(self.out, self.path/'release')
        self.assertEqual(result['models'], ['BA01', 'BB01', 'RA01'])
        with zipfile.ZipFile(result['path']) as archive:
            names = set(archive.namelist())
        self.assertLessEqual({'index.html', 'waffen.html', 'roboter.html', '3d.html', 'web/site.css', 'web/catalog.js', 'sheets/RA01.dc.html',
                              f"web/{site.THREE['file']}", f"web/{site.THREE['license_file']}", 'specs/RA01.spec.json'}, names)
        self.assertFalse([n for n in names if n.startswith(('models3d/', 'assets/'))])

    def test_robot_needs_prompts(self):
        self.prepare()
        (self.out/'prompts/RA01.prompts.json').unlink()
        with self.assertRaisesRegex(ValueError, 'prompts/RA01'):
            release_assets.package(self.out, self.path/'release')

    def test_missing_page_link_fails(self):
        self.prepare()
        write(self.out/'waffen.html', self.page('waffen.html').replace('sheets/BA01.dc.html', 'sheets/BB01.dc.html'))
        with self.assertRaisesRegex(ValueError, 'Viewer'):
            release_assets.package(self.out, self.path/'release')

    def test_3d_zip_is_separate_deterministic_and_complete(self):
        self.prepare()
        one = release_assets.package_3d(self.out, self.path/'a')
        other = release_assets.package_3d(self.out, self.path/'b')
        self.assertEqual(one['sha256'], other['sha256'])
        self.assertTrue(one['path'].endswith('-3d-dry-run.zip'))
        with zipfile.ZipFile(one['path']) as archive:
            self.assertEqual(set(archive.namelist()), {'models3d/BA01.js', 'models3d/BB01.js', 'models3d/RA01.js', 'release-manifest-3d.json'})
            manifest = json.loads(archive.read('release-manifest-3d.json'))
            for name, digest in manifest['sha256'].items():
                self.assertEqual(hashlib.sha256(archive.read(name)).hexdigest(), digest)

    def test_3d_zip_rejects_missing_and_foreign_data(self):
        self.prepare()
        with self.assertRaisesRegex(ValueError, 'fehlen'):
            release_assets.package_3d(self.out, self.path/'a', ['BZ99'])
        write(self.out/'models3d/BA01.js', self.page('models3d/BB01.js'))
        with self.assertRaisesRegex(ValueError, 'widersprechen'):
            release_assets.package_3d(self.out, self.path/'a', ['BA01'])


if __name__ == '__main__':
    unittest.main()
