"""Kleine Selbsttests fuer das ausgelagerte Bodeneichen-Modul."""

import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

projekt_ordner = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spielmodule_ordner = os.path.join(projekt_ordner, "spielmodule")
if projekt_ordner not in sys.path:
    sys.path.insert(0, projekt_ordner)
if spielmodule_ordner not in sys.path:
    sys.path.insert(0, spielmodule_ordner)

import pygame
import boden
import iso

pygame.init()
fenster = pygame.display.set_mode((320, 200))

boden.initialisieren(fenster, 48)
assert boden.BODEN_FARBEN[0] == (160, 140, 110)
assert boden.BODEN_FARBEN[1] == (100, 160, 80)
assert boden.ISO_UEBERLAPPUNG == 2
raute = boden._iso_bild(1)
assert raute is not None
assert raute.get_width() == 98
assert raute.get_height() == 50

karte = [
    [0, 1, 2, 3],
    [1, 0, 3, 2],
]
boden.karte_zeichnen(
    karte, True, False, 4, 2, 0, 82, 320, 200)

boden.karte_zeichnen(
    karte, False, False, 4, 2, 0, 82, 320, 200)

# Jedes 2D-Bodenbild wird nur einmal pro Bodentyp und Kachelgroesse skaliert.
alte_scale = pygame.transform.scale
alter_cache = dict(boden._2d_cache)
alte_kachel_groesse = boden._kachel_groesse
skalierungen = []


def scale_mit_zaehler(bild, groesse):
    skalierungen.append((bild, groesse))
    return alte_scale(bild, groesse)


try:
    pygame.transform.scale = scale_mit_zaehler
    boden._2d_cache.clear()
    boden.karte_zeichnen(
        karte, False, False, 4, 2, 0, 0, 320, 200)
    assert len(skalierungen) == len(boden._bilder) == 4
    boden.karte_zeichnen(
        karte, False, False, 4, 2, 0, 0, 320, 200)
    assert len(skalierungen) == 4
    assert all(groesse == (50, 50) for _, groesse in skalierungen)

    boden.initialisieren(fenster, 32)
    boden.karte_zeichnen(
        karte, False, False, 4, 2, 0, 0, 320, 200)
    assert len(skalierungen) == 8
    assert all(groesse == (34, 34) for _, groesse in skalierungen[4:])
    boden.karte_zeichnen(
        karte, False, False, 4, 2, 0, 0, 320, 200)
    assert len(skalierungen) == 8
    print("2D-Bildcache: 4 Bodentypen je Kachelgroesse einmal skaliert")
finally:
    pygame.transform.scale = alte_scale
    boden._2d_cache.clear()
    boden._2d_cache.update(alter_cache)
    boden.initialisieren(fenster, alte_kachel_groesse)

# Das Culling darf keine sichtbare Kachel auslassen und soll deutlich
# weniger Rasterfelder pruefen als ein vollstaendiger Karten-Durchlauf.
test_karte = [[1 for _ in range(60)] for _ in range(40)]
alte_raster_zu_welt = iso.raster_zu_welt
gepruefte_kacheln = []


def raster_zu_welt_mit_zaehler(spalte, zeile):
    gepruefte_kacheln.append((spalte, zeile))
    return alte_raster_zu_welt(spalte, zeile)


iso.raster_zu_welt = raster_zu_welt_mit_zaehler
for kamera_x, kamera_y in ((0, 0), (500, 800), (-900, 50)):
    erste_spalte, letzte_spalte, erste_zeile, letzte_zeile = (
        iso.sichtbarer_bereich(
            kamera_x, kamera_y, 320, 200, 60, 40))
    kandidaten = [
        (spalte, zeile)
        for zeile in range(erste_zeile, letzte_zeile)
        for spalte in range(erste_spalte, letzte_spalte)
    ]
    anzahl_vorheriger_pruefungen = len(gepruefte_kacheln)
    boden.karte_zeichnen(
        test_karte, True, False, 60, 40,
        kamera_x, kamera_y, 320, 200)
    durchlauf = gepruefte_kacheln[anzahl_vorheriger_pruefungen:]
    assert durchlauf[:len(kandidaten)] == kandidaten
    sichtbare_kacheln = set()
    for zeile in range(40):
        for spalte in range(60):
            ecke_x, ecke_y = alte_raster_zu_welt(spalte, zeile)
            bild_x = ecke_x - kamera_x
            bild_y = ecke_y - kamera_y
            if (bild_x + iso.ISO_HALB_BREITE < 0
                    or bild_x - iso.ISO_HALB_BREITE > 320
                    or bild_y + iso.ISO_KACHEL_HOEHE < 0
                    or bild_y > 200):
                continue
            sichtbare_kacheln.add((spalte, zeile))
    assert sichtbare_kacheln.issubset(set(kandidaten))
    assert len(kandidaten) < 60 * 40
    print(
        f"Iso-Culling: {60 * 40} Kartenfelder -> "
        f"{len(kandidaten)} Kandidaten bei Kamera "
        f"({kamera_x}, {kamera_y})")
iso.raster_zu_welt = alte_raster_zu_welt

print("BODEN_TESTS_OK")
