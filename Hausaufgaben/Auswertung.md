Ich habe die Ideen-Datei gelesen. Hier ist meine Einschätzung zur Machbarkeit für die Winterferien (2 Wochen, einzelne Schüler oder Teams):

---

## 📋 Bewertung der Schülerideen

### 🏛️ Julian: Alte Ruinen

**Bewertung: ⚠️ TEILWEISE MACHBAR (mit Vereinfachungen)**

| Aspekt | Einschätzung | Begründung |
|--------|-------------|------------|
| Ruinen auf Karte generieren | ✅ Einfach | `items.py` existiert bereits; `items_generieren()` verteilt Items bei Spielstart |
| 3-stufiger Erkundungsprozess | ⚠️ Aufwendig | Benötigt neuen Tick-Zustand pro Ruine, Zustandsmaschine, Speichern/Laden |
| Forschungstrupp ausbilden | ✅ Machbar | `ressourcen_dict` + `GEBAEUDE_WIRTSCHAFT` können Kosten/Personal abbilden |
| Zeitbasierte Dauern (3min, 2min, 5-10min) | ⚠️ Komplex | Aktueller Tick läuft 1×/Sekunde; würde neuen Timer pro Ruine brauchen |
| Ruine verschwindet nach Abschluss | ✅ Einfach | `liste_items.remove(ruine)` |
| Belohnung: 1-3 Forschungs-Techs freischalten | ✅ Machbar | `forschung.py` hat `TECHNOLOGIEN` und Freischalt-Logik |

**Empfohlene Vereinfachung für Schüler:**
- Ruinen als **Item auf der Karte** (wie Fels/Kristall)
- Beim Rechtsklick öffnet sich ein Menü mit den 3 Schritten (statt echtzeitbasiert)
- Jeder Schritt kostet Ressourcen + verbraucht einen Tick
- Nach Abschluss: Ruine verschwindet, Forschungspunkte + 1 Tech freigeschaltet

**Fazit:** Machbar in 2 Wochen, wenn der Zeit-Aspekt vereinfacht wird (schrittweise Menü statt echter Timer).

---

### 🌍 David: Überarbeitung anderer Planeten

**Bewertung: ❌ ZU UMFANGREICH für einzelne Ferienaufgabe**

| Aspekt | Einschätzung | Begründung |
|--------|-------------|------------|
| Neue Terrain-Texturen | ✅ Einfach | `boden.py` existiert; neue PNGs in `bilder/terrain/` |
| 1-2 neue Ressourcen pro Planet | ⚠️ Aufwendig | `ressourcen_dict`, `SPEICHER_BASIS`, `RESSOURCEN_NAMEN`, HUD-Anpassung |
| Neue Items für neue Ressourcen | ✅ Machbar | `items.py` existiert |
| Neue Gebäude für neue Ressourcen | ⚠️ Komplex | `GEBAEUDE_TYPEN` + `GEBAEUDE_WIRTSCHAFT` (Index-Reihenfolge beachten!), Bilder, Kategorien |
| Forschung nur auf spezifischem Planet | ❌ Sehr komplex | Forschung ist global; müsste an aktive Kolonie/Planet gekoppelt werden |
| Neue Planeten freischalten bei vollen Chunks | ❌ Sehr komplex | `chunks.py`, `kolonien.py`, planet-wechsel-Logik existiert nicht |

**Empfohlene Vereinfachung:**
- Nur **einen** neuen Planeten mit **einer** neuen Ressource
- **Keine** neuen Gebäude (nur bestehende nutzen die neue Ressource)
- **Keine** planet-gebundene Forschung (nur normale Forschung)
- **Keine** automatische Planeten-Freischaltung (manuell im Menü wählbar)

**Fazit:** Zu viel für 2 Wochen Ferien als Einzelaufgabe. Wäre eher ein Projekt für ein ganzes Schulhalbjahr oder ein Team von 3-4 Schülern.

---

## 🎯 Meine Empfehlung für die Ferienaufgabe

| Schüler | Empfehlung | Grund |
|---------|-----------|-------|
| **Julian** | **Ja, mit Vereinfachungen** | Ruinen als Item + schrittweises Menü statt Echtzeit-Timer |
| **David** | **Nein, zu groß** | Oder drastisch reduziert (1 Planet, 1 Ressource, keine neuen Gebäude) |

### Alternative kleine Ideen für David (falls er etwas anderes will):
- Ein neues Gebäude mit Bild + Wirtschaftsdaten (einfach, Index ans Ende hängen)
- Eine neue Ressource mit Produktion über ein bestehendes Gebäude
- Ein neues Ereignis (Meteorit, Sonneneruption) in `ereignisse.py`
- Eine grafische Verbesserung (z. B. Gebäude-Schatten, Terrain-Übergänge)

---

## 📝 Nächste Schritte

Soll ich dir helfen, eine **vereinfachte Version von Julians Ruinen-Idee** als Code-Vorlage vorzubereiten (mit Kommentaren für die Schüler)? Oder soll ich David eine **kleinere Alternative** vorschlagen, die in 2 Wochen machbar ist?