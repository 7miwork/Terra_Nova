# Protokoll — 13.12.2026

**Kurs:** Fortgeschrittener Kurs  
**Projekt:** Terra_Nova  

## Zusammenfassung

Ferienprojekt-Hilfe-Kommentare wurden in den Code eingebaut, damit Schüler
während der Winterferien eigenständig an einem Mini-Update arbeiten können.
Die Kommentare geben Orientierung, schränken aber die freie Projektwahl nicht
ein.

## Durchgeführte Arbeiten

- `main.py`: Umfassender "FERIENPROJEKT-HILFE"-Abschnitt (Zeilen 109-155) mit
  Anleitung für neue Gebäude, Ressourcen, Steuerung, Terrain und Testing
- `spielmodule/gebaeude.py`: "FERIENPROJEKT-HILFE"-Abschnitt mit Anleitung zum
  Hinzufügen neuer Gebäude (Index-Reihenfolge beachten, GEBAEUDE_WIRTSCHAFT
  synchron halten, Bild unter bilder/gebaeude/)
- `spielmodule/ressourcen.py`: "FERIENPROJEKT-HILFE"-Abschnitt mit
  Wirtschaftserweiterungshinweisen (GEBAEUDE_WIRTSCHAFT, GEBAEUDE_ZUFRIEDENHEIT,
  ressourcen_dict, SPEICHER_BASIS)
- `tests/check.py`: "FERIENPROJEKT-KONTROLLE"-Abschnitt mit Erklärung der 10
  Prüfpunkte und Hinweisen für neue Gebäude
- `CHANGELOG.md`: Eintrag für 13.12.2026 ergänzt
- `Handbuch Mike.md`: Abschnitt 16 verweist bereits auf die
  Ferienprojekt-Hilfe-Kommentare (war bereits aktuell)

## Fehler und Lösung

- Bei der Einbau der Kommentare in `ressourcen.py` wurde versehentlich die
  Listendeklaration `GEBAEUDE_WIRTSCHAFT = [` entfernt. Dies führte zu einem
  `IndentationError` beim Import in `main.py`. Behebung: Wiederherstellung der
  `GEBAEUDE_WIRTSCHAFT = [` Deklaration vor den Einträgen.
- Bei der Einbau der Kommentare in `gebaeude.py` fehlte das `#` Präfix bei
  einer Kommentarzeile (Zeile 30). Behebung durch Korrektur des Kommentar-
  Präfixes.

## Validierung

- `python -m py_compile main.py`: COMPILE_OK
- `python -m py_compile spielmodule/ressourcen.py`: COMPILE_OK
- `python -m py_compile spielmodule/gebaeude.py`: COMPILE_OK
- `python -m py_compile tests/check.py`: COMPILE_OK
- `python tests/check.py`: CHECK_OK
- `python main.py`: Spiel startet erfolgreich (keine Import- oder Startfehler)

## Geänderte Dateien

- `main.py`
- `spielmodule/gebaeude.py`
- `spielmodule/ressourcen.py`
- `tests/check.py`
- `CHANGELOG.md`
- `Protokolle/Protokoll_2026-12-13.md` (neu)

## Offene Punkte / Nächste Schritte

- Optional: Ferienprojekt-Hilfe-Kommentare in weitere Dateien einbauen
  (z. B. `spielmodule/hud.py`, `spielmodule/panel.py`, `spielmodule/ereignisse.py`)
- Schüler erhalten die Aufgabe und beginnen mit der Planung (Aufgabe 1 aus
  `Hausaufgaben/Ferienprojekt_2026.md`)
- Schüler sollen die Easter-Egg-Flags entdecken und ausprobieren:
  `EASTER_EGG_RAINBOW_BUILDINGS`, `EASTER_EGG_UPSIDE_DOWN`,
  `EASTER_EGG_SECRET_SKY`, `EASTER_EGG_SECRET_MESSAGE`,
  `EASTER_EGG_FREE_BUILD`