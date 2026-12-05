"""Register der eigenständigen Kit-Entwürfe (VA01, Serien Volt-01 bis Volt-11, seit 0.61 EXTENDED EA–EN): Blatt-ID → Modul, Serie → Blätter.

Eigenes Modul statt Paket-`__init__` (0.60): `formgen.models.weapons` wird auch vom Generator (Linie T) importiert; ein Register im
`__init__` zöge VA01 → `extended_lines` → Raster und Website in die Code-Closure der Geometrie-Stufe."""
from . import design_sheets, extended_sheets, swift_series, va01_longspan, volt01, volt02, volt03, volt04, volt05, volt06, volt07, volt08, volt09, volt10, volt11, volt12, volt13, volt14, volt15, volt16, volt17

VOLT = (volt01, volt02, volt03, volt04, volt05, volt06, volt07, volt08,
        volt09, volt10, volt11, volt12, volt13, volt14, volt15, volt16, volt17)
SERIES = {module.SERIES: tuple(module.SHEETS) for module in (*VOLT, swift_series)}
SERIES.update({name: tuple(entries) for name, entries in swift_series.STATIC_SERIES.items()})
SERIES.update({"ZERO": tuple(design_sheets.ZERO), "DaVinci": tuple(design_sheets.DAVINCI)})
AUTHORED = {va01_longspan.SHEET: va01_longspan, **extended_sheets.SHEETS,
            **{sid: entry for module in VOLT for sid, entry in module.SHEETS.items()},
            **swift_series.SHEETS, **design_sheets.ZERO, **design_sheets.DAVINCI}
EXTENDED = extended_sheets.IDS   # 0.61: Blätter der EXTENDED-Reihe (Linie A–N), Auswahl `--series EXTENDED` bzw. `EXTENDED-<Linie>`
