"""Gebäudetypen, Bildzuordnung, Kategorien und Mehrkachel-Platzierung."""

import os

# Bilderpfade kommen aus pfade.py, nicht aus dem Ort dieses Moduls.
import pfade
import pygame
import iso           # Isometrische Ansicht: Rauten und Sortierung (Schritt 4)
import forschung
import math          # Für Regenbogen-Farben (Easter Egg)


# ══════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-EASTER-EGG: Versteckte Funktionen für entdeckungsfreudige Schüler
# ══════════════════════════════════════════════════════════════════════════════
#
# Aktivieren mit True, deaktivieren mit False.
# Wenn deaktiviert, haben diese Flags keinerlei Einfluss auf den Spielablauf.
# Schüler, die den Code durchstöbern, können diese Funktionen entdecken und
# ausprobieren!
#
# 1. Regenbogen-Gebäude: Alle Gebäude wechseln ständig ihre Farbe.
EASTER_EGG_RAINBOW_BUILDINGS = False
#
# 2. Kopfüber-Ansicht: Alle Gebäude-Bilder werden auf den Kopf gestellt.
EASTER_EGG_UPSIDE_DOWN = False
#
# ══════════════════════════════════════════════════════════════════════════════


# ══════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-HILFE: Neue Gebäude hinzufügen
# ══════════════════════════════════════════════════════════════════════════════
#
# Wenn du ein neues Gebäude hinzufügen willst, lies die Aufgabenbeschreibung
# in Hausaufgaben/Ferienprojekt_2026.md dir zuerst durch!
#
# Vorgehensweise (WICHTIG: Index-Reihenfolge beachten!):
# 1. Unten an GEBAEUDE_TYPEN Liste anhaengen (Index muss frei sein!)
#    Format: {"name": "DeinName", "bild": "dein_bild.png", "farbe": (R,G,B),
#             "kuerzel": "Buchstabe", "taste": "Ziffer", "breite": Spalten,
#             "hoehe": Zeilen}
#
# 2. Passenden Eintrag in GEBAEUDE_WIRTSCHAFT in ressourcen.py anhaengen
#    (gleicher Index, gleiche Position! Die ersten 12 Einträge duerfen nicht
#    verschoben werden, damit alte Spielstände lesbar bleiben)
#
# 3. Neuen Eintrag in GEBAEUDE_KATEGORIEN hinzufügen (optional),
    # je nachdem welche Zifferntaste/Kategorie er zugeordnet werden soll.
#
# 4. Bild unter bilder/gebaeude/ ablegen (oder Platzhalter-Bild nutzen)
#
# 5. Neuen Test unter tests/ starten, danach tests/check.py ausfuehren
#
# WICHTIG:
# - Neue Typen immer HINTEN anhaengen! Umsortieren zerbricht alte Spielstände.
# - GEBAEUDE_WIRTSCHAFT und GEBAEUDE_TYPEN muessen gleiche Laenge haben.
# - tests/check.py prueft, dass Anzahl und Bilder übereinstimmen.
# - Jedes Gebäude braucht ein Bild (oder einen passenden Platzhalter).
#
# Beispiel (am Ende der Liste einfügen):
# {"name": "Park", "bild": "park.png", "farbe": (80, 190, 100),
#  "kuerzel": "P", "taste": "", "breite": 1, "hoehe": 1},
#
# ═════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-HILFE: Neue Gebäude hinzufügen
# ═════════════════════════════════════════════════════════════════════════════
#
# Wenn du ein neues Gebäude hinzufügen willst, lies die Aufgabenbeschreibung
# in Hausaufgaben/Ferienprojekt_2026.md dir zuerst durch!
#
# Vorgehensweise (WICHTIG: Index-Reihenfolge beachten!):
# 1. Unten an GEBAEUDE_TYPEN Liste anhaengen (Index muss frei sein!)
#    Format: {"name": "DeinName", "bild": "dein_bild.png", "farbe": (R,G,B),
#             "kuerzel": "Buchstabe", "taste": "Ziffer", "breite": Spalten,
#             "hoehe": Zeilen}
#
# 2. Passenden Eintrag in GEBAEUDE_WIRTSCHAFT in ressourcen.py anhaengen
#    (gleicher Index, gleiche Position! Die ersten 12 Einträge duerfen nicht
#    verschoben werden, damit alte Spielstände lesbar bleiben)
#
# 3. Neuen Eintrag in GEBAEUDE_KATEGORIEN hinzufügen (optional),
#    je nachdem welche Zifferntaste/Kategorie er zugeordnet werden soll.
#
# 4. Bild unter bilder/gebaeude/ ablegen (oder Platzhalter-Bild nutzen)
#
# 5. Neuen Test unter tests/ starten, danach tests/check.py ausfuehren
#
# WICHTIG:
# - Neue Typen immer HINTEN anhaengen! Umsortieren zerbricht alte Spielstände.
# - GEBAEUDE_WIRTSCHAFT und GEBAEUDE_TYPEN muessen gleiche Laenge haben.
# - tests/check.py prueft, dass Anzahl und Bilder übereinstimmen.
# - Jedes Gebäude braucht ein Bild (oder einen passenden Platzhalter).
#
# Beispiel (am Ende der Liste einfügen):
# {"name": "Park", "bild": "park.png", "farbe": (80, 190, 100),
#  "kuerzel": "P", "taste": "", "breite": 1, "hoehe": 1},
#
# Das Park-Gebaeude wurde bereits als Platzhalter hinzugefuegt - du kannst
# dein eigenes Bild zeichnen oder den bestehenden verwenden!
GEBAEUDE_TYPEN = [
    {"name": "Basis", "bild": "basis.png", "farbe": (100, 180, 255), "kuerzel": "B", "taste": "1", "breite": 1, "hoehe": 1},
    {"name": "Reaktor", "bild": "reaktor.png", "farbe": (255, 200, 50), "kuerzel": "R", "taste": "2", "breite": 1, "hoehe": 1},
    {"name": "Farm", "bild": "farm.png", "farbe": (80, 200, 100), "kuerzel": "F", "taste": "3", "breite": 1, "hoehe": 1},
    {"name": "Holzfaeller", "bild": "holzfaeller.png", "farbe": (160, 120, 60), "kuerzel": "H", "taste": "4", "breite": 1, "hoehe": 1},
    {"name": "Steinmetz", "bild": "steinmetz.png", "farbe": (140, 140, 150), "kuerzel": "S", "taste": "5", "breite": 1, "hoehe": 1},
    {"name": "Marktplatz", "bild": "marktplatz.png", "farbe": (220, 180, 80), "kuerzel": "M", "taste": "6", "breite": 1, "hoehe": 1},
    {"name": "Wohnhaus", "bild": "wohnhaus.png", "farbe": (180, 120, 200), "kuerzel": "W", "taste": "7", "breite": 1, "hoehe": 1},
    {"name": "Universitaet", "bild": "universitaet.png", "farbe": (150, 200, 255), "kuerzel": "L", "taste": "8", "breite": 2, "hoehe": 3},
    {"name": "Mine", "bild": "mine.png", "farbe": (110, 110, 120), "kuerzel": "M", "taste": "9", "breite": 1, "hoehe": 1},
    {"name": "Strasse", "bild": "strasse.png", "farbe": (90, 90, 95), "kuerzel": "S", "taste": "0", "breite": 1, "hoehe": 1},
    # Straße: Das Bild wird dynamisch nach den Verbindungen (N/E/S/W) gewählt.
    # Siehe STRASSE_VERBINDUNGEN_ZU_BILD und strasse_bild_fuer_verbindungen().
    {"name": "Fusionsreaktor", "bild": "fusionsreaktor.png", "farbe": (255, 110, 210), "kuerzel": "F", "taste": "G", "breite": 1, "hoehe": 1},
    {"name": "Roboterfabrik", "bild": "roboterfabrik.png", "farbe": (100, 210, 210), "kuerzel": "R", "taste": "T", "breite": 1, "hoehe": 1},
    {"name": "Stahlwerk", "bild": "stahlwerk.png", "farbe": (230, 130, 70), "kuerzel": "S", "taste": "", "breite": 1, "hoehe": 1},
    {"name": "Gewaechshaus", "bild": "gewaechshaus.png", "farbe": (100, 220, 130), "kuerzel": "G", "taste": "", "breite": 1, "hoehe": 1},
    {"name": "Lagerhaus", "bild": "lagerhaus.png", "farbe": (100, 170, 220), "kuerzel": "L", "taste": "", "breite": 1, "hoehe": 1},
    {"name": "Wohnblock", "bild": "wohnblock.png", "farbe": (190, 140, 220), "kuerzel": "W", "taste": "", "breite": 1, "hoehe": 1},
    {"name": "Handelsposten", "bild": "handelsposten.png", "farbe": (240, 190, 80), "kuerzel": "H", "taste": "", "breite": 1, "hoehe": 1},
    {"name": "Koloniezentrum", "bild": "koloniezentrum.png", "farbe": (120, 220, 255), "kuerzel": "K", "taste": "", "breite": 1, "hoehe": 1},
    # Das Bild nutzt zunächst die vorhandene Mine als Platzhalter. So kann
    # die Klasse die Funktion sofort testen; ein eigenes Bild ist später eine
    # geeignete Schüler-Erweiterung.
    {"name": "Eisenmine", "bild": "mine_eisen.png", "farbe": (210, 130, 90), "kuerzel": "E", "taste": "", "breite": 1, "hoehe": 1},
    # Schülergebäude: Der Park verbessert die Versorgung der Bevölkerung.
    {"name": "Park", "bild": "park.png", "farbe": (80, 190, 100), "kuerzel": "P", "taste": "", "breite": 1, "hoehe": 1},
    # Schülergebäude: Der Solarreaktor liefert Energie ohne Kohleverbrauch.
    {"name": "Solarreaktor", "bild": "solareaktor_32x32.png", "farbe": (70, 170, 240), "kuerzel": "S", "taste": "", "breite": 1, "hoehe": 1},
    # ── Fortgeschrittener Kurs (Gegner): Verteidigung, Indizes 21 bis 23 ─────
    # NEUE TYPOLEN werden immer HINTEN angehaengt: Spielstaende speichern den
    # Typ-Index, therefore wuerde Umsortieren alte Spielstaende zerstoeren.
    # Die Bilder sind Platzhalter (mit bilder_erzeugen.py erzeugt) — die
    # Schuelerinnen und Schueler zeichnen spaeter eigene (wie bei Park/Solar).
    {"name": "Kaserne", "bild": "kaserne.png", "farbe": (190, 90, 90), "kuerzel": "K", "taste": "", "breite": 1, "hoehe": 1},
    {"name": "Raumschiffwerft", "bild": "raumschiffwerft.png", "farbe": (150, 160, 220), "kuerzel": "W", "taste": "", "breite": 2, "hoehe": 2},
    {"name": "Laserturm", "bild": "laserturm.png", "farbe": (255, 120, 120), "kuerzel": "T", "taste": "", "breite": 1, "hoehe": 1},
]

# Die Zifferntasten wählen Kategorien statt einzelner Gebäude. Mehrere Gebäude
# dürfen in mehreren Kategorien erscheinen; das macht die Auswahl verständlich.
GEBAEUDE_KATEGORIEN = {
    "1": {"name": "Basis / Kolonie-Zentrum", "typen": [0]},
    "2": {"name": "Erzeuger / Rohstoffe", "typen": [1, 2, 3, 4, 8, 13, 18]},
    "3": {"name": "Wohngebäude", "typen": [6, 15]},
    "4": {"name": "Veredelung / Fabriken", "typen": [5, 11, 12]},
    "5": {"name": "Forschung / Bildung", "typen": [7]},
    "6": {"name": "Energie", "typen": [1, 10, 20]},
    "7": {"name": "Infrastruktur", "typen": [9, 14]},
    "8": {"name": "Handel", "typen": [5, 16]},
    # Fortgeschrittener Kurs (Gegner): Kategorie 9 bündelt jetzt Prestige
    # UND Verteidigung, deshalb hat sie einen neuen Namen bekommen.
    "9": {"name": "Spezial / Verteidigung", "typen": [17, 19, 20, 21, 22, 23]},
}

_fenster = None
_kachel_groesse = 48
_iso_ansicht = True    # True = Rauten (Schritt 4), False = alte Rechtecke
_bilder = {}
_bilder_cache = {}
_kuerzel_cache = {}
_schrift = None


def ansicht_setzen(iso_an):
    """Schaltet die Gebaeude-Ansicht um (fuer den Unterrichts-Vergleich).

    main.py gibt hier ISO_ANSICHT weiter, damit beide Dateien dieselbe
    Ansicht zeigen. Ohne diese Funktion muesste gebaeude.py die Konstante
    aus main.py importieren — das gaebe einen Kreis-Import.
    """
    global _iso_ansicht
    _iso_ansicht = bool(iso_an)


def gebaeude_initialisieren(fenster_obj, kachel_groesse):
    global _fenster, _kachel_groesse, _bilder, _bilder_cache
    global _kuerzel_cache, _schrift
    _fenster = fenster_obj
    _kachel_groesse = kachel_groesse
    # Gebäude-Bilder liegen nun im Unterordner bilder/gebaeude/
    # (Sortierung nach Schüler-Hausaufgabe: Bilder nach Typ getrennt)
    bilder_ordner = pfade.BILDER_GEBAEUDE
    _bilder = {}
    _bilder_cache = {}
    _kuerzel_cache = {}
    _schrift = pygame.font.Font(None, 23)
    for typ_daten in GEBAEUDE_TYPEN:
        dateiname = typ_daten.get("bild")
        if not dateiname:
            continue
        bild_pfad = os.path.join(bilder_ordner, dateiname)
        if os.path.exists(bild_pfad):
            _bilder[typ_daten["name"]] = pygame.image.load(bild_pfad).convert_alpha()
    # Straßenbilder aus bilder/strasse/ laden (für dynamische Bildwahl nach Verbindungen)
    strasse_bilder_laden()


def bild_fuer_typ(typ_index, groesse=(30, 30)):
    """Liefert eine gecachte Bildvorschau für das Baumenü oder None.

    ``smoothscale`` ist eine vergleichsweise teure Bildoperation. Da sich die
    Vorschaugrößen selten ändern, wird jedes Ergebnis nur einmal berechnet.
    """
    if not (0 <= typ_index < len(GEBAEUDE_TYPEN)):
        return None
    name = GEBAEUDE_TYPEN[typ_index]["name"]
    bild = _bilder.get(name)
    if bild is None:
        return None
    schluessel = (name, tuple(groesse))
    if schluessel not in _bilder_cache:
        _bilder_cache[schluessel] = pygame.transform.smoothscale(bild, groesse)
    return _bilder_cache[schluessel]


# ═══════════════════════════════════════════════════════════════════
# STRASSEN-BILDER MIT ROTATIONEN UND KREUZUNGEN
# ═══════════════════════════════════════════════════════════════════

# Richtungskürzel: N=(0,-1), E=(1,0), S=(0,1), W=(-1,0) in Gitterkoordinaten.
# In der Iso-Projektion zeigen diese Schritte nach NE, SE, SW und NW.

_STRASSE_BILDER = {}           # geladene Straßenbilder: dateiname -> Surface
_STRASSE_BILD_CACHE = {}       # gecachete skalierte Versionen

# Mapping: Richtungskombination -> Dateiname
# Die Schülerbilder aus bilder/strasse/ werden nach diesen Kombinationen zugeordnet.
# Die Richtungskürzel beziehen sich auf Gitterkoordinaten (N=oben, E=rechts, S=unten, W=links).
STRASSE_VERBINDUNGEN_ZU_BILD = {
    frozenset(["N", "S"]): "strasse_gerade_ne_sw.png",
    frozenset(["E", "W"]): "strasse_gerade_nw_se.png",
    frozenset(["N", "E"]): "strasse_kurve_ne_se.png",
    frozenset(["E", "S"]): "strasse_kurve_se_sw.png",
    frozenset(["S", "W"]): "strasse_kurve_sw_nw.png",
    frozenset(["W", "N"]): "strasse_kurve_nw_ne.png",
    frozenset(["E", "S", "W"]): "strasse_t_ohne_ne.png",
    frozenset(["N", "S", "W"]): "strasse_t_ohne_se.png",
    frozenset(["N", "E", "W"]): "strasse_t_ohne_sw.png",
    frozenset(["N", "E", "S"]): "strasse_t_ohne_nw.png",
    frozenset(["N", "E", "S", "W"]): "strasse_kreuz.png",
}

STRASSE_GEGENRICHTUNG = {"N": "S", "E": "W", "S": "N", "W": "E"}


def strasse_bilder_laden():
    """Lädt alle Straßenbilder aus bilder/strasse/.

    Die Iso-Grafiken sind bereits richtig gedreht und werden nur noch auf
    die Kachelgröße skaliert.
    """
    global _STRASSE_BILDER
    strasse_ordner = pfade.BILDER_STRASSE
    if not os.path.isdir(strasse_ordner):
        return
    for datei in sorted(os.listdir(strasse_ordner)):
        if datei.endswith(".png"):
            pfad = os.path.join(strasse_ordner, datei)
            try:
                bild = pygame.image.load(pfad).convert_alpha()
                _STRASSE_BILDER[datei] = bild
            except pygame.error:
                pass


def strasse_bild_fuer_verbindungen(verbindungen, groesse):
    """Liefert das passende Straßenbild für eine Richtungskombination.

    `verbindungen` ist eine frozenset mit Richtungskürzeln (z. B. {"N", "E"}).
    Gibt None zurück, wenn kein passendes Bild gefunden wurde.
    """
    if not verbindungen:
        # Keine Verbindungen: Fallback auf gerade Straße (N+S)
        verbindungen = frozenset(["N", "S"])
    elif len(verbindungen) == 1:
        richtung = next(iter(verbindungen))
        gegenrichtung = STRASSE_GEGENRICHTUNG.get(richtung)
        if gegenrichtung is not None:
            verbindungen = frozenset((richtung, gegenrichtung))

    dateiname = STRASSE_VERBINDUNGEN_ZU_BILD.get(verbindungen)
    if dateiname is None:
        # Unbekannte Kombination: Fallback auf gerade Straße
        dateiname = "strasse_gerade_nw_se.png"

    bild = _STRASSE_BILDER.get(dateiname)
    if bild is None:
        return None

    schluessel = (dateiname, tuple(groesse))
    if schluessel not in _STRASSE_BILD_CACHE:
        _STRASSE_BILD_CACHE[schluessel] = pygame.transform.smoothscale(
            bild, groesse)
    return _STRASSE_BILD_CACHE[schluessel]


def strasse_verbindungen_berechnen(gebaeude_daten, liste_gebaeude):
    """Berechnet für ein Straßengebäude, in welche Richtungen es verbunden ist.

    Prüft die vier Nachbar-Kacheln (N, E, S, W) auf andere Straßengebäude.
    Gibt eine frozenset mit Richtungskürzeln zurück (z. B. {"N", "E"}).
    """
    x = gebaeude_daten.get("kachel_x", 0)
    y = gebaeude_daten.get("kachel_y", 0)

    verbindungen = set()
    for nachbar_x, nachbar_y, richtung in (
        (x, y - 1, "N"),  # oben (Norden)
        (x + 1, y, "E"),  # rechts (Osten)
        (x, y + 1, "S"),  # unten (Süden)
        (x - 1, y, "W"),  # links (Westen)
    ):
        for anderer in liste_gebaeude:
            if anderer is gebaeude_daten:
                continue
            if (anderer.get("typ") == 9 and  # STRASSE_TYP = 9
                    anderer.get("kachel_x") == nachbar_x and
                    anderer.get("kachel_y") == nachbar_y):
                verbindungen.add(richtung)
                break

    return frozenset(verbindungen)


def strasse_verbindungen_aktualisieren(liste_gebaeude):
    """Aktualisiert die Verbindungs-Richtungen aller Straßengebäude.

    Wird nach jedem Bauen/Abreissen aufgerufen, damit sich die Straßenbilder
    automatisch anpassen (z. B. aus einer Geraden wird eine Kreuzung).
    Die Schülerwünsche (Drehungen und Kreuzungen werden gewechselt) werden hier umgesetzt.
    """
    for gebaeude in liste_gebaeude:
        if gebaeude.get("typ") == 9:  # STRASSE_TYP
            gebaeude["verbindungen"] = strasse_verbindungen_berechnen(
                gebaeude, liste_gebaeude)


def kategorie_auswahl(kategorie_taste, position=0):
    daten = GEBAEUDE_KATEGORIEN.get(str(kategorie_taste))
    if not daten or not daten["typen"]:
        return 0
    position %= len(daten["typen"])
    return daten["typen"][position]


def kategorie_name(kategorie_taste):
    daten = GEBAEUDE_KATEGORIEN.get(str(kategorie_taste))
    return daten["name"] if daten else "Schnellzugriff"


def kategorie_typen(kategorie_taste):
    daten = GEBAEUDE_KATEGORIEN.get(str(kategorie_taste))
    return list(daten["typen"]) if daten else []


def kategorie_weiter(kategorie_taste, position, delta):
    typen = kategorie_typen(kategorie_taste)
    if not typen:
        return 0, 0
    position = (position + delta) % len(typen)
    return position, typen[position]


def _masse_fuer_typ(typ_index):
    typ_daten = GEBAEUDE_TYPEN[typ_index]
    return typ_daten.get("breite", 1), typ_daten.get("hoehe", 1)


def gebaeude_flaeche(typ_index, kachel_x, kachel_y):
    breite, hoehe = _masse_fuer_typ(typ_index)
    return [(kachel_x + dx, kachel_y + dy)
            for dy in range(hoehe) for dx in range(breite)]


def _gebaeude_flaeche(gebaeude):
    return gebaeude_flaeche(gebaeude["typ"], gebaeude["kachel_x"], gebaeude["kachel_y"])


def _kompakt_erlaubt(typ_index):
    breite, hoehe = _masse_fuer_typ(typ_index)
    return (breite == 1 and hoehe == 1 and
            forschung.ist_technologie_erforscht("kompakte_maschinen") and
            typ_index not in (0, 9))


def kann_platzieren(liste_gebaeude, typ_index, kachel_x, kachel_y,
                    karten_breite=None, karten_hoehe=None):
    # Die Basis ist das zentrale Gebäude der Kolonie und darf genau einmal
    # existieren. Diese Prüfung muss vor der Flächenprüfung stehen, damit auch
    # eine zweite Basis auf einem freien Bauplatz verhindert wird.
    if typ_index == 0 and any(g.get("typ") == 0 for g in liste_gebaeude):
        return False

    neue_flaeche = set(gebaeude_flaeche(typ_index, kachel_x, kachel_y))
    if karten_breite is not None and karten_hoehe is not None:
        if any(x < 0 or y < 0 or x >= karten_breite or y >= karten_hoehe
               for x, y in neue_flaeche):
            return False
    ueberlappungen = []
    for vorhandenes in liste_gebaeude:
        if neue_flaeche.intersection(_gebaeude_flaeche(vorhandenes)):
            ueberlappungen.append(vorhandenes)
    if not ueberlappungen:
        return True
    if len(neue_flaeche) != 1 or any(len(_gebaeude_flaeche(g)) != 1 for g in ueberlappungen):
        return False
    if len(ueberlappungen) >= 2 or not _kompakt_erlaubt(typ_index):
        return False
    return _kompakt_erlaubt(ueberlappungen[0]["typ"])


def gebaeude_platzieren(liste_gebaeude, typ_index, kachel_x, kachel_y,
                        karten_breite=None, karten_hoehe=None):
    if not kann_platzieren(liste_gebaeude, typ_index, kachel_x, kachel_y,
                           karten_breite, karten_hoehe):
        print(f"Die Fläche ab ({kachel_x}, {kachel_y}) ist bereits belegt oder liegt außerhalb der Karte.")
        return False
    neues_gebaeude = {"typ": typ_index, "kachel_x": kachel_x,
                      "kachel_y": kachel_y, "arbeitet": False}
    if typ_index == 3 and forschung.ist_technologie_erforscht("forstwirtschaft"):
        neues_gebaeude["wald_vorrat"] = 30
        neues_gebaeude["wald_nachwuchs"] = 0
    # Straße: erste Verbindungs-Richtungen berechnen (wird später in logistik.netz_aktualisieren()
    # erneut aktualisiert, damit auch benachbarte Straßen ihr Bild anpassen).
    if typ_index == 9:  # STRASSE_TYP
        neues_gebaeude["verbindungen"] = strasse_verbindungen_berechnen(
            neues_gebaeude, liste_gebaeude)
    liste_gebaeude.append(neues_gebaeude)
    breite, hoehe = _masse_fuer_typ(typ_index)
    print(f"{GEBAEUDE_TYPEN[typ_index]['name']} auf ({kachel_x}, {kachel_y}) platziert ({breite}x{hoehe} Kacheln).")
    return True


def gebaeude_abreissen(liste_gebaeude, kachel_x, kachel_y):
    for gebaeude in list(liste_gebaeude):
        if (kachel_x, kachel_y) in _gebaeude_flaeche(gebaeude):
            if gebaeude["typ"] == 0:
                print("Die Basis kann nicht abgerissen werden.")
                return None
            typ_index = gebaeude["typ"]
            liste_gebaeude.remove(gebaeude)
            return typ_index
    return None


def _position_fuer_stapel(liste_gebaeude, gebaeude):
    gleiche = [g for g in liste_gebaeude
               if len(_gebaeude_flaeche(g)) == 1
               and g["kachel_x"] == gebaeude["kachel_x"]
               and g["kachel_y"] == gebaeude["kachel_y"]]
    return gleiche.index(gebaeude) if gebaeude in gleiche else 0


def _warnsymbol_zeichnen(rect):
    """Zeichnet ein gelbes Warndreieck fuer ein Gebaeude ohne Strasse.

    Fortgeschrittener Kurs (Logistik): Das Dreieck sitzt unten links am
    Gebaeude. Es ist bewusst eine andere Form und eine andere Ecke als
    der rote Kreis ("arbeitet nicht"), damit beide Zeichen klar
    unterscheidbar sind.
    """
    links = rect.left + 3
    unten = rect.bottom - 3
    punkte = [(links + 7, unten - 14), (links, unten), (links + 14, unten)]
    pygame.draw.polygon(_fenster, (255, 205, 70), punkte)
    pygame.draw.polygon(_fenster, (70, 45, 0), punkte, 1)
    schrift = _schrift or pygame.font.Font(None, 23)
    zeichen = schrift.render("!", True, (70, 45, 0))
    _fenster.blit(zeichen, zeichen.get_rect(center=(links + 7, unten - 5)))


def _quader_zeichnen(farbe, fuss_x, fuss_y, breite, hoehe):
    """Zeichnet einen einfachen Iso-Quader als Gebaeude-Ersatz.

    Manche Gebaeudetypen haben (noch) kein Bild — statt eines flachen
    Rechtecks malen wir einen kleinen Klotz: helle Oberseite, linke Seite
    dunkler, rechte Seite am dunkelsten. So erkennt man sofort, dass das
    ein Platzhalter ist und kein fertiges Haus. Die Hoehe waechst mit der
    Gebaeudegroesse.
    """
    kacheln = max(1, breite * hoehe // max(1, breite))
    quader_hoehe = 32 * kacheln
    halb = breite * iso.ISO_KACHEL_BREITE // 4   # halbe Kachelbreite (48)
    # Sechs Punkte beschreiben den Klotz: oben, zwei Schulter-Ecken,
    # zwei Seiten-Ecken und die Fussspitze in der Mitte.
    spitze = (fuss_x, fuss_y)
    oben = (fuss_x, fuss_y - quader_hoehe - iso.ISO_HALB_HOEHE)
    links = (fuss_x - halb, fuss_y - quader_hoehe // 2)
    rechts = (fuss_x + halb, fuss_y - quader_hoehe // 2)
    oben_links = (fuss_x - halb, oben[1] + iso.ISO_HALB_HOEHE)
    oben_rechts = (fuss_x + halb, oben[1] + iso.ISO_HALB_HOEHE)
    dunkel = tuple(max(0, kanal - 60) for kanal in farbe)
    dunkler = tuple(max(0, kanal - 100) for kanal in farbe)
    # Linke Seite (dunkler), rechte Seite (am dunkelsten), Dach (hell).
    pygame.draw.polygon(_fenster, dunkel, [oben_links, oben, spitze, links])
    pygame.draw.polygon(_fenster, dunkler, [oben, oben_rechts, rechts, spitze])
    pygame.draw.polygon(_fenster, farbe, [oben_links, links, rechts, oben_rechts])
    return pygame.Rect(fuss_x - halb, oben[1], halb * 2,
                       spitze[1] - oben[1])


def _gebauede_bild_rechteck(gebaeude, typ_index, typ_daten, breite, hoehe,
                            fuss_x, fuss_y, stapel_index):
    """Baut das Bildschirm-Rechteck fuer ein Gebaeude in der Iso-Ansicht.

    Das Bild steht als Billboard mit seiner unteren Mitte auf dem
    Fusspunkt (untere Rautenecke der vordersten Kachel) und fuegt sich
    in die Iso-Kachel ein: Die Breite passt zur Kachelbreite (96px), die
    Hoehe ragt nach oben, damit Gebaeude raumlich wirken.
    """
    kachel_breite = iso.ISO_KACHEL_BREITE    # 96
    kachel_hoehe = iso.ISO_KACHEL_HOEHE      # 48

    if typ_index == 9:
        bild_breite = kachel_breite
        bild_hoehe = kachel_hoehe
        links = fuss_x - bild_breite // 2
    elif breite == 1 and hoehe == 1 and stapel_index:
        # Zweites Gebaeude auf derselben Kachel: kleiner, rechts oben.
        bild_breite = kachel_breite // 2 - 8
        bild_hoehe = kachel_hoehe * 2 - 8
        links = fuss_x + 6
    else:
        # Normales Gebaeude: Breite fuellt die Kachel (fast) aus.
        bild_breite = max(breite, hoehe) * kachel_breite - 8
        # Hoehe: Gebaeude ragen nach oben, damit sie hintereinander erkennbar
        # sind (Universitaet nutzt das aus).
        bild_hoehe = max(kachel_hoehe * 2, bild_breite * 3 // 4) \
            if (breite > 1 or hoehe > 1) else kachel_hoehe * 2 - 8
        links = fuss_x - bild_breite // 2
    oben = fuss_y - bild_hoehe
    return pygame.Rect(links, oben, bild_breite, bild_hoehe)


def _regenbogen_bild_anwenden(bild, gebaeude_daten):
    """Wendet eine Regenbogen-Farbe auf ein Gebäude-Bild an (Easter Egg).

    Die Farbe wechselt über die Zeit und ist leicht abhängig von der
    Gebäude-Position, sodass benachbarte Gebäude leicht unterschiedliche
    Farbtöne haben.
    """
    zeit = pygame.time.get_ticks() / 400.0
    pos_faktor = (
        gebaeude_daten.get("kachel_x", 0) * 0.05 +
        gebaeude_daten.get("kachel_y", 0) * 0.05
    )
    farbton = (zeit + pos_faktor) % 1.0
    r = int(128 + 127 * math.sin(farbton * 6.283185))
    g = int(128 + 127 * math.sin((farbton + 0.33) * 6.283185))
    b = int(128 + 127 * math.sin((farbton + 0.67) * 6.283185))
    temp_bild = bild.copy()
    temp_bild.fill((r, g, b, 255), special_flags=pygame.BLEND_RGBA_MULT)
    return temp_bild


def _gebauede_zeichen_einmal(gebaeude, typ_index, typ_daten, breite, hoehe,
                             fuss_x, fuss_y, stapel_index, schrift):
    """Zeichnet EIN Gebaeude in der Iso-Ansicht (Bild oder Quader).

    Das Ergebnis ist das Bildschirm-Rechteck des Gebaeudes: Daran haengen
    Kuerzel, Warn-Dreieck und roter Punkt — so verrutscht nichts.
    """
    bild_vorhanden = False
    if breite == 1 and hoehe == 1 and stapel_index:
        # Zweites Gebaeude auf derselben Kachel: kleiner, rechts oben.
        rect = _gebauede_bild_rechteck(gebaeude, typ_index, typ_daten,
                                       breite, hoehe, fuss_x, fuss_y,
                                       stapel_index)
        if typ_index == 9:
            # Straße: dynamisches Bild nach Verbindungen
            bild = strasse_bild_fuer_verbindungen(
                gebaeude.get("verbindungen", frozenset()), rect.size)
        else:
            bild = bild_fuer_typ(typ_index, rect.size)
        if bild is not None:
            # FERIENPROJEKT-EASTER-EGG: Regenbogen-Farbe / Kopfüber-Ansicht
            if EASTER_EGG_RAINBOW_BUILDINGS:
                bild = _regenbogen_bild_anwenden(bild, gebaeude)
            if EASTER_EGG_UPSIDE_DOWN:
                bild = pygame.transform.flip(bild, False, True)
            _fenster.blit(bild, rect)
            bild_vorhanden = True
        else:
            pygame.draw.rect(_fenster, typ_daten["farbe"], rect)
    elif typ_index == 9 and strasse_bild_fuer_verbindungen(
            gebaeude.get("verbindungen", frozenset()), (8, 8)) is not None:
        # Straße mit dynamischem Bild (gerade, Kurve, T-Kreuzung, X-Kreuzung)
        # basierend auf den Verbindungen zu benachbarten Straßen.
        rect = _gebauede_bild_rechteck(gebaeude, typ_index, typ_daten,
                                       breite, hoehe, fuss_x, fuss_y,
                                       stapel_index)
        bild = strasse_bild_fuer_verbindungen(
            gebaeude.get("verbindungen", frozenset()), rect.size)
        # FERIENPROJEKT-EASTER-EGG: Regenbogen-Farbe / Kopfüber-Ansicht
        if EASTER_EGG_RAINBOW_BUILDINGS:
            bild = _regenbogen_bild_anwenden(bild, gebaeude)
        if EASTER_EGG_UPSIDE_DOWN:
            bild = pygame.transform.flip(bild, False, True)
        _fenster.blit(bild, rect)
    elif bild_fuer_typ(typ_index, (8, 8)) is not None:
        # Normales Gebaeude mit Bild: Billboard auf dem Fusspunkt.
        rect = _gebauede_bild_rechteck(gebaeude, typ_index, typ_daten,
                                       breite, hoehe, fuss_x, fuss_y,
                                       stapel_index)
        bild = bild_fuer_typ(typ_index, rect.size)
        # FERIENPROJEKT-EASTER-EGG: Regenbogen-Farbe / Kopfüber-Ansicht
        if EASTER_EGG_RAINBOW_BUILDINGS:
            bild = _regenbogen_bild_anwenden(bild, gebaeude)
        if EASTER_EGG_UPSIDE_DOWN:
            bild = pygame.transform.flip(bild, False, True)
        _fenster.blit(bild, rect)
        bild_vorhanden = True
    else:
        # Kein Bild vorhanden: Iso-Quader als Platzhalter.
        rect = _quader_zeichnen(typ_daten["farbe"], fuss_x, fuss_y,
                                max(1, breite), hoehe)
    # Der weisse Rahmen wurde entfernt, da die gedrehten Gebaeude-Bilder
    # aus terra_nova_24_gebaeude_pngs bereits saubere eigene Rander haben.
    if typ_index != 9 and (
            (breite == 1 and hoehe == 1) or not bild_vorhanden):
        text_schluessel = (typ_index, (20, 20, 20))
        if text_schluessel not in _kuerzel_cache:
            _kuerzel_cache[text_schluessel] = schrift.render(
                typ_daten["kuerzel"], True, (20, 20, 20))
        text = _kuerzel_cache[text_schluessel]
        if breite == 1 and hoehe == 1:
            _fenster.blit(text, text.get_rect(center=rect.center))
        else:
            _fenster.blit(text, (rect.left + 6, rect.top + 4))
    if gebaeude.get("arbeitet") is False and typ_index not in (0, 9, 14, 17):
        pygame.draw.circle(_fenster, (220, 70, 70),
                           (rect.right - 7, rect.top + 7), 4)
    # Fortgeschrittener Kurs (Logistik): Gelbes Warndreieck, wenn keine
    # Strasse zur Basis fuehrt. Der Grund steht direkt im Gebaeude.
    if gebaeude.get("stillstand_grund"):
        _warnsymbol_zeichnen(rect)


def _gebaeude_iso_zeichnen(liste_gebaeude, kamera_x, kamera_y, schrift):
    """Zeichnet alle Gebaeude in der Iso-Ansicht (hinten zuerst).

    Die Sortierung kommt aus iso.py und benutzt die vorderste Kachel des
    Fussabdrucks — so ueberdeckt zum Beispiel die 2x3-Universitaet alles
    hinter ihr und nichts vor ihr. Der Stapel-Zaehler laeuft ueber die
    sortierte Liste: Das aendert nur, WELCHES der beiden Gebaeude kleiner
    gemalt wird, nicht die Spiellogik.
    """
    # Der Schlüssel ist die belegte Kachel. So wird die Stapelposition in
    # einem Durchlauf ermittelt, statt für jedes Gebäude die ganze Liste zu
    # durchsuchen.
    stapel_zaehler = {}
    sortiert = iso.zeichen_reihenfolge(liste_gebaeude, _gebaeude_flaeche)
    for gebaeude in sortiert:
        typ_index = gebaeude["typ"]
        typ_daten = GEBAEUDE_TYPEN[typ_index]
        breite, hoehe = _masse_fuer_typ(typ_index)
        stapel_index = 0
        if breite == 1 and hoehe == 1:
            stapel_schluessel = (gebaeude["kachel_x"], gebaeude["kachel_y"])
            stapel_index = stapel_zaehler.get(stapel_schluessel, 0)
            stapel_zaehler[stapel_schluessel] = stapel_index + 1
        fuss_spalte, fuss_zeile = iso._fuss_vorne(gebaeude, _gebaeude_flaeche)
        fuss_x, fuss_y = iso.kachel_unten_mitte(fuss_spalte, fuss_zeile,
                                               kamera_x, kamera_y)
        # Ganz ausserhalb des Bildes malen wir nichts (spart Rechenzeit).
        if (fuss_x < -200 or fuss_x > _fenster.get_width() + 200
                or fuss_y < -200 or fuss_y > _fenster.get_height() + 200):
            continue
        schatten_breite = iso.ISO_HALB_BREITE * max(1, breite)
        schatten_hoehe = iso.ISO_KACHEL_HOEHE * max(1, hoehe) // 3
        schatten = [
            (fuss_x, fuss_y - 2),
            (fuss_x + schatten_breite // 2, fuss_y + schatten_hoehe // 2),
            (fuss_x, fuss_y + schatten_hoehe),
            (fuss_x - schatten_breite // 2, fuss_y + schatten_hoehe // 2),
        ]
        pygame.draw.polygon(_fenster, (20, 20, 20, 55), schatten)
        _gebauede_zeichen_einmal(gebaeude, typ_index, typ_daten, breite,
                                 hoehe, fuss_x, fuss_y, stapel_index, schrift)



def gebaeude_zeichnen(liste_gebaeude, kamera_x, kamera_y):
    """Zeichnet alle Gebaeude — in Iso hinten zuerst, sonst wie frueher.

    Der Iso-Pfad sortiert die Gebaeude mit iso.zeichen_reihenfolge (nach
    der vordersten Fussabdruck-Kachel) und malt jedes als Billboard oder
    Quader. Der 2D-Pfad darunter ist der unveraenderte alte Code zum
    Vergleichen im Unterricht. Die Stapel-Logik (zweites 1x1-Gebaeude auf
    derselben Kachel) gibt es in beiden Pfaden.
    """
    if _fenster is None:
        return
    schrift = _schrift or pygame.font.Font(None, 23)
    if _iso_ansicht:
        _gebaeude_iso_zeichnen(liste_gebaeude, kamera_x, kamera_y, schrift)
        return
    # Der Schlüssel ist die belegte Kachel. So wird die Stapelposition in
    # einem Durchlauf ermittelt, statt für jedes Gebäude die ganze Liste zu
    # durchsuchen.
    stapel_zaehler = {}
    for gebaeude in liste_gebaeude:
        typ_index = gebaeude["typ"]
        typ_daten = GEBAEUDE_TYPEN[typ_index]
        breite, hoehe = _masse_fuer_typ(typ_index)
        pixel_x = gebaeude["kachel_x"] * _kachel_groesse - kamera_x
        pixel_y = gebaeude["kachel_y"] * _kachel_groesse - kamera_y
        voll_breite = breite * _kachel_groesse
        voll_hoehe = hoehe * _kachel_groesse
        stapel_index = 0
        if breite == 1 and hoehe == 1:
            stapel_schluessel = (gebaeude["kachel_x"], gebaeude["kachel_y"])
            stapel_index = stapel_zaehler.get(stapel_schluessel, 0)
            stapel_zaehler[stapel_schluessel] = stapel_index + 1
        if pixel_x + voll_breite < 0 or pixel_y + voll_hoehe < 0:
            continue
        if pixel_x > _fenster.get_width() or pixel_y > _fenster.get_height():
            continue
        if breite > 1 or hoehe > 1:
            rect = pygame.Rect(pixel_x + 4, pixel_y + 4,
                               voll_breite - 8, voll_hoehe - 8)
        else:
            if stapel_index:
                x_offset, y_offset = _kachel_groesse // 2, _kachel_groesse // 2
                groesse = _kachel_groesse // 2
            else:
                # Strasse soll die Kachel fast voll ausfuellen (weniger Rand)
                if typ_daten.get("kuerzel") == "S":
                    x_offset = y_offset = 2
                    groesse = _kachel_groesse - 4
                else:
                    x_offset = y_offset = 4
                    groesse = _kachel_groesse - 8
            rect = pygame.Rect(pixel_x + x_offset, pixel_y + y_offset,
                               groesse, groesse)
        bild = bild_fuer_typ(typ_index, rect.size)
        if bild is not None:
            _fenster.blit(bild, rect)
        else:
            pygame.draw.rect(_fenster, typ_daten["farbe"], rect)
        pygame.draw.rect(_fenster, (255, 255, 255), rect, 2)
        if bild is None or (breite == 1 and hoehe == 1):
            text_schluessel = (typ_index, (20, 20, 20))
            if text_schluessel not in _kuerzel_cache:
                _kuerzel_cache[text_schluessel] = schrift.render(
                    typ_daten["kuerzel"], True, (20, 20, 20))
            text = _kuerzel_cache[text_schluessel]
            if breite == 1 and hoehe == 1:
                _fenster.blit(text, text.get_rect(center=rect.center))
            else:
                _fenster.blit(text, (rect.left + 6, rect.top + 4))
        if gebaeude.get("arbeitet") is False and typ_index not in (0, 9, 14, 17):
            pygame.draw.circle(_fenster, (220, 70, 70), (rect.right - 7, rect.top + 7), 4)
        # Fortgeschrittener Kurs (Logistik): Gelbes Warndreieck, wenn keine
        # Strasse zur Basis fuehrt. Der Grund steht direkt im Gebaeude.
        if gebaeude.get("stillstand_grund"):
            _warnsymbol_zeichnen(rect)
