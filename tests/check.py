"""Schnelle Konsistenzkontrolle für die aktuelle Stunde-11-Version."""

import os
import sys

# Projektstamm und Spielmodule: main.py und flache Modulimporte sind erreichbar.
projekt_ordner = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spielmodule_ordner = os.path.join(projekt_ordner, "spielmodule")
if spielmodule_ordner not in sys.path:
    sys.path.insert(0, spielmodule_ordner)

import pfade

import gebaeude
import ressourcen
import forschung
import gegner
import ton
import achievements
import missionen
import handel
import ereignisse
import statistik

print('=== GEBAEUDE_TYPEN ===')
for i, daten in enumerate(gebaeude.GEBAEUDE_TYPEN):
    bild = daten.get('bild', '')
    bild_pfad = os.path.join(pfade.BILDER_GEBAEUDE, bild)
    print(f"  [{i}] {daten['name']} | {daten['breite']}x{daten['hoehe']} | "
          f"Bild: {bild} ({'vorhanden' if os.path.exists(bild_pfad) else 'FEHLT'})")

print('\n=== GEBAEUDE_WIRTSCHAFT ===')
for i, wirtschaft in enumerate(ressourcen.GEBAEUDE_WIRTSCHAFT):
    print(f"  [{i}] {ressourcen._gebaeude_name_fuer_index(i)} | {wirtschaft}")

print('\n=== KATEGORIEN ===')
for taste, kategorie in gebaeude.GEBAEUDE_KATEGORIEN.items():
    namen = [gebaeude.GEBAEUDE_TYPEN[i]['name'] for i in kategorie['typen']]
    print(f"  [{taste}] {kategorie['name']}: {', '.join(namen)}")

print('\n=== TECHNOLOGIEN ===')
for i, technologie in enumerate(forschung.TECHNOLOGIEN):
    print(f"  [{i}] {technologie['id']} | {technologie['name']} | "
          f"{technologie['kategorie']} | {technologie['kosten']} Punkte | {technologie['zeit']} Ticks")

# ═════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-KONTROLLE: Konsistenz-Check für das Mini-Update
# ════════════════════════════════════════════════════════════════════════════
#
# Dieser Skript prüft, dass alle Änderungen konsistent sind.
# Führe ihn immer aus, bevor du fertig bist:
#   python tests/check.py
#
# Was geprüft wird:
# 1. GEBAEUDE_TYPEN und GEBAEUDE_WIRTSCHAFT haben gleiche Länge
#    (Indizes müssen identisch bleiben!)
# 2. Alle Gebäude haben eine gültige Bilddatei unter bilder/gebaeude/
# 3. Kategorien enthalten die erwarteten Gebäudetypen
# 4. Gegner- und Verteidigungs-Constanten sind gesetzt
# 5. Sounds und Bilder für Fortgeschrittenen Kurs vorhanden
# 6. Achievements und Missionen im gültigen Format
# 7. HUD und Panel-Module sind richtig verdrahtet
# 8. Balancing-Werte (Fusionsreaktor, Gewächshaus, Marktplatz) korrekt
# 9. Systemausfall- und Beschädigungs-Faktoren korrekt
# 10. 37 Achievements passen in das Menü (3 Spalten × 13 Zeilen)
#
# Wenn du neue Gebäude hinzugefügt hast, werden folgende Prüfen fehlschlagen,
# bis du auch die zugehörigen Daten ergänzt hast:
# - Zeile 49:	assert len(gebaeude.GEBAEUDE_TYPEN) == len(ressourcen.GEBAEUDE_WIRTSCHAFT)
# - Zeile 50:	assert all(os.path.exists(...)) für alle Bilder
# - Zeile 78:	assert Verteidigungstypen in Kategorie 9
# - Zeilen 96-97:	assert Bilder für Kaserne, Raumschiffwerft, Laserturm
#
# NEUE IDEEN:
# - Neue Gebäude: Eintrag an Ende von GEBAEUDE_TYPEN in gebaeude.py
#   und entsprechenden Eintrag bei GEBAEUDE_WIRTSCHAFT in ressourcen.py
#   hinzufügen, Bild unter bilder/gebaeude/ ablegen
# - Neue Ressource: Neustart des Spiels empfohlen (Indizes erhalten bleiben)
# - Neue Taste: Prüfen, ob S/V/Leertaste nicht bereits belegt (s. main.py)
#
# WICHTIG: Ändere NIEMALS die Reihenfolge der ersten 12 Einträge in
# GEBAEUDE_TYPEN/GEBAEUDE_WIRTSCHAFT - dann brechen alte Spielstände!
#
# Ergebnis: Wenn alles OK steht am Ende: CHECK_OK
# Wenn Fehler: Sorgfältig die Meldungen lesen und beheben!

print('\n=== GEGNER UND VERTEIDIGUNG (Phase 4) ===')
# Automat: Feste Werte aus der Aufgabe.
assert gegner.FRIEDENSZEIT_TICKS == 150
assert gegner.ANGRIFFS_INTERVALL == (100, 160)
assert gegner.WARNZEIT_TICKS == 25
assert gegner.BANNER_TICKS == 6
assert gegner.PLUENDERUNG_ANTEIL == 0.30
assert gegner.VERLUST_ANTEIL == 0.2
assert gegner.angriffsstaerke(10, 3) == 21.0          # 6 + 12 + 3
assert gegner.verteidigungsstaerke({}, []) == 0.0
# Die sechs geschuetzten Werte duerfen NIE in der Pluenderungsliste stehen.
_geschuetzt = {"bevoelkerung", "forschung", "roboter",
               "zufriedenheit", "verteidiger", "raumschiffe"}
assert not (_geschuetzt & set(gegner.PLUENDERUNG_RESSOURCEN))
assert gegner.regelwerk_gegner_aktiv(None) is True
assert gegner.regelwerk_gegner_aktiv({"gegner_aktiv": False}) is False

print('\n=== MILITAER-RESSOURCEN UND -GEBaeude ===')
for _name in ("verteidiger", "raumschiffe"):
    assert _name in ressourcen.RESSOURCEN_NAMEN, _name
    assert _name in ressourcen.SPEICHER_BASIS, _name
assert len(ressourcen.GEBAEUDE_ZUFRIEDENHEIT) == len(ressourcen.GEBAEUDE_WIRTSCHAFT)
assert ressourcen.MAX_VERTEIDIGER_ANTEIL == 0.30
# Kategorie 9 "Spezial / Verteidigung" enthaelt alle sechs Militaergebaeude.
_kat9 = gebaeude.GEBAEUDE_KATEGORIEN['9']
assert set(_kat9['typen']) >= {17, 19, 20, 21, 22, 23}, _kat9
print(f"  [9] {_kat9['name']}: {_kat9['typen']}")

print('\n=== MILITAER-TECHNOLOGIEN ===')
_ids = {t['id'] for t in forschung.TECHNOLOGIEN}
for _tid in ("militaertraining", "raumschiffbau", "laserverteidigung", "schutzschilde"):
    assert _tid in _ids, _tid
    print(f"  OK {_tid}")
for _typ in (21, 22, 23):
    _frei = ressourcen.GEBAEUDE_WIRTSCHAFT[_typ].get("freischaltung", {})
    if _frei.get("typ") == "forschung":
        assert _frei.get("technologie") in _ids, (_typ, _frei)

print('\n=== SOUNDS UND BILDER (Phase 4) ===')
for _ereignis in ("angriff_warnung", "abwehr_erfolg", "ausgeraubt"):
    _pfad = os.path.join(pfade.AUDIO, ton.SOUNDS[_ereignis])
    assert os.path.exists(_pfad), _pfad
    print(f"  OK {_ereignis} -> {ton.SOUNDS[_ereignis]}")
for _bild in ("kaserne.png", "raumschiffwerft.png", "laserturm.png"):
    assert os.path.exists(os.path.join(pfade.BILDER_GEBAEUDE, _bild)), _bild
    print(f"  OK bilder/{_bild}")

print('\n=== ACHIEVEMENTS UND MISSION (Phase 4) ===')
_ach_ids = {e['id'] for e in achievements.ACHIEVEMENTS}
assert {"erste_abwehr", "festung", "flotte"} <= _ach_ids
assert len(achievements.ACHIEVEMENTS) <= 39   # Anzeige: 3 Spalten a 13 Zeilen
assert any(m['id'] == "kaserne_bauen" for m in missionen.MISSIONEN)
assert len(missionen.MISSIONEN) <= 24         # Anzeige: 3 Spalten a 8 Zeilen
print(f"  {len(achievements.ACHIEVEMENTS)} Achievements, "
      f"{len(missionen.MISSIONEN)} Missionen — passen ins Menü")

print('\n=== SCHWEBENDE FENSTER UND HUD ===')
import hud
import panel
for _name in ("frame_start", "zeichnen", "maus_ereignis", "panel_rect",
              "titel_rect", "knopf_rechtecke", "umschalten", "verschieben",
              "minimieren_setzen", "zustand_zuruecksetzen"):
    assert hasattr(panel, _name), f"panel.{_name} fehlt"
assert panel.TITEL_HOEHE == 22 and panel.RAND_FENSTER == 4
assert hud.HUD_HOEHE == 82 and hud._RESSOURCEN_SPALTEN == 6
assert hasattr(hud, "ressourcen_leiste_layout") and hasattr(hud, "_letztes_layout")
# Verdrahtung: jedes Fenster zeichnet genau ein Modul, alle Mauspfade sind da
_quellen = {}
for _datei in ("main.py", "hud.py", "gegner.py"):
    _pfad = os.path.join(projekt_ordner, _datei) if _datei == "main.py" else os.path.join(spielmodule_ordner, _datei)
    with open(_pfad, encoding="utf-8") as _f:
        _quellen[_datei] = _f.read()
for _datei, _muss in (("hud.py", 'panel.zeichnen("uebersicht"'),
                      ("hud.py", 'panel.zeichnen("bauinfo"'),
                      ("gegner.py", 'panel.zeichnen("verteidigung"'),
                      ("main.py", 'panel.zeichnen("ziel"'),
                      ("main.py", "panel.frame_start()"),
                      ("main.py", "panel.maus_ereignis(ereignis)"),
                      ("main.py", "panels_anordnen()")):
    assert _muss in _quellen[_datei], f"{_datei}: {_muss}"
print("  OK 4 Fenster, Maus-/Klick-Pfad und Leisten-Layout verdrahtet")

print('\n=== BALANCING, EREIGNISSE UND STATISTIK (Phase 5) ===')
# Balancing: die drei geschwaechten Gebaeude
assert ressourcen.GEBAEUDE_WIRTSCHAFT[10]['produktion']['energie'] == 20, 'Fusionsreaktor'
assert ressourcen.GEBAEUDE_WIRTSCHAFT[13]['produktion']['nahrung'] == 6, 'Gewaechshaus'
assert ressourcen.GEBAEUDE_WIRTSCHAFT[5]['produktion']['gold'] == 10, 'Marktplatz'
assert handel.TAUSCH_VERHALTNIS == 3
print('  OK Fusionsreaktor 20, Gewaechshaus 6, Marktplatz 10, Handel 3:1')

# Ereignisse: Konstanten und Kopplung an die Produktion (ohne pygame pruefbar)
assert ereignisse.DAUER_TICKS == 180          # 3 Minuten Spielzeit
assert ereignisse.REPARATUR_KOSTEN == 100
assert ereignisse.MAX_EINSATZ == 75
assert ereignisse.METEOR_GEBAEUDE == 10
assert ressourcen.SYSTEMAUSFALL_FAKTOR == 0.70
assert ressourcen.BESCHAEDIGT_FAKTOR == 0.20
for _name in ("ereignisse_tick", "ereignis_ausloesen", "systemausfall_reparieren",
              "angebot_abschicken", "angebot_ablehnen", "angebot_ist_offen",
              "menu_zeichnen", "zustand_exportieren", "zustand_importieren"):
    assert hasattr(ereignisse, _name), f'ereignisse.{_name} fehlt'
_werte = {"gold": 400, "energie": 0, "holz": 400, "stein": 400,
          "bevoelkerung": 30, "nahrung": 100, "kohle": 400, "eisen": 0,
          "roboter": 0, "stahl": 0, "forschung": 0}
_geb = [{"typ": 1, "arbeitet": True}]
_heil, _kaputt = dict(_werte), dict(_werte)
ressourcen.zustand_importieren({})
ressourcen.ressourcen_produzieren(_heil, _geb)
ressourcen.energie_stoerung_setzen(ereignisse.DAUER_TICKS)
ressourcen.ressourcen_produzieren(_kaputt, _geb)
assert _heil['energie'] > 0, 'Reaktor produziert nicht'
assert abs(_kaputt['energie'] - _heil['energie'] * 0.70) < 0.01
ressourcen.energie_stoerung_setzen(0)
ressourcen.gebaeude_beschaedigen(_geb[0], ereignisse.DAUER_TICKS)
assert ressourcen.gebaeude_beschaedigt(_geb[0])
print('  OK Systemausfall -30 % und Meteoritenschauer -80 % wirken in der Produktion')

# Statistik: Felder, Anzeige und Verknuepfung mit den Achievements
assert 'zeit' in statistik.FELDER and 'gebaeude' in statistik.FELDER
assert len(statistik.uebersicht_zeilen()) == len(statistik.FELDER)
for _name in ("laden", "speichern", "neue_partie", "zustand_zuruecksetzen",
              "profil", "profil_werte", "partei_werte", "menu_zeichnen"):
    assert hasattr(statistik, _name), f'statistik.{_name} fehlt'
assert {'gebaeude', 'forschung'}.issubset(statistik.profil())
print('  OK Statistik mit Profil, Partie und Overlay')

# Neue Achievements: Ziel, Bedingung und Profil-Anbindung
assert len(achievements.ACHIEVEMENTS) == 37, '37 Ziele passen in 3 Spalten mit 13'
for _ziel in ('architekt', 'forschungslegende', 'stahlzeitalter'):
    assert achievements.eintrag(_ziel) is not None, _ziel
print('  OK 37 Achievements inklusive der drei neuen Langzeitziele')

print('\nCHECK_OK')
