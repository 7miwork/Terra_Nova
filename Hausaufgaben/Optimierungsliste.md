# Optimierungsliste: Terra_Nova

**Abgabe:** beim nächsten Unterrichtstermin
**Name:** ___________________________
**Gespielte Spielregel:** ___________________________
**Gespielte Spielzeit:** ___________________ Minuten

## Worum geht es?

Diese Liste zeigt eine bereits eingebaute Optimierung und weitere Ideen, die
ihr untersuchen könnt. Die eingebaute Änderung könnt ihr im Spiel und mit
einem Test prüfen. Ihr sollt keine Dateien verschieben oder löschen.

## Optimierungen und Ideen

| Nr. | Bereich | Datei/Funktion | Stand | Was könnt ihr prüfen? |
|:---:|:--------|:---------------|:------|:----------------------|
| 1 | Isometrischer Boden | `spielmodule/boden.py`, `_iso_zeichnen()` | Eingebaut | Es werden nur Kacheln im sichtbaren Rasterbereich betrachtet. |
| 2 | 2D-Terrainbilder | `spielmodule/boden.py`, `_2d_bild()` | Eingebaut | Skalierte Bilder werden nach Bodentyp und Kachelgröße wiederverwendet. |
| 3 | Gebäude in Iso-Ansicht | `spielmodule/gebaeude.py`, `_gebaeude_iso_zeichnen()` | Idee | Gebäude werden vor dem Zeichnen sortiert; prüft, ob unsichtbare Gebäude vorher herausgefiltert werden könnten. |

## Aufgabe 1: Eingebaute Optimierung testen (100 Punkte)

1. Startet das Spiel mit `python main.py` und bewegt die Kamera in der
   isometrischen Ansicht über verschiedene Kartenbereiche. Bleiben die
   sichtbaren Bodenkacheln und der Kartenrand vollständig?
2. Führt `python tests/test_boden.py` aus. Der Test zeigt für drei
   Kamerapositionen, wie viele der 2.400 Kartenfelder als Kandidaten geprüft
   werden.
3. Erklärt in eigenen Worten, warum der Test zusätzlich prüft, dass alle
   tatsächlich sichtbaren Kacheln in diesem Kandidatenbereich liegen.
4. Der Test zählt außerdem die Skalierungen in der 2D-Ansicht. Erklärt,
   warum ein weiterer Frame mit denselben Bodentypen keine neuen Skalierungen
   braucht und warum eine andere Kachelgröße eigene Bilder benötigt.

**Beobachtung und Testergebnis:**

__________________________________________________________________

__________________________________________________________________

## Aufgabe 2: Eine weitere Idee untersuchen (100 Punkte)

Wählt genau **eine** Idee aus der Tabelle. Sucht die Stelle im echten Code,
beschreibt die wiederholte Arbeit und überlegt euch eine Messung, mit der ihr
prüfen könnt, ob die Änderung einen Vorteil bringt.

| Gewählte Idee | Wiederholte Arbeit | Mögliche Messung |
|:--------------|:-------------------|:-----------------|
| | | |

## Aufgabe 3: Änderung sicher planen (100 Punkte)

Erstellt einen kurzen Plan für eure gewählte Idee:

1. Welche Datei und Funktion würdet ihr ändern?
2. Welchen Test würdet ihr vor und nach der Änderung starten?
3. Welches sichtbare oder messbare Ergebnis darf sich nicht verschlechtern?

**Plan:**

__________________________________________________________________

__________________________________________________________________

__________________________________________________________________

## Hinweise

- Die Karten- und Zeichenlogik darf keine sichtbaren Kacheln auslassen.
- Ein kleinerer Kandidatenbereich ist ein messbarer Arbeitsaufwand, aber nicht
  automatisch ein Beweis für mehr Bilder pro Sekunde.
- Der 2D-Bildcache spart wiederholte Skalierungen, braucht aber für jede
  benutzte Kachelgröße eigene Bildkopien.
- Vergleicht vor und nach einer Änderung dieselbe Ansicht und dieselben
  Kamerapositionen.
- Passende Tests: `python tests/test_boden.py`, `python tests/test_iso.py`
  und `python tests/check.py`.
