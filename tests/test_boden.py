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
