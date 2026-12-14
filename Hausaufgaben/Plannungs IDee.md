Ich bin wieder im **Plan-Modus** – ich darf keine Dateien ändern. Ich präsentiere dir hier meinen Plan für die vereinfachten Schüler-Ideen, und du kannst mich in den Act-Modus schalten, wenn du bereit bist.

---

## Plan: Julian (Alte Ruinen) + David (Kleinere Alternative)

### 1. Julian: Vereinfachte "Alte Ruinen" (machbar in 2 Wochen)

**Konzept:** Ruine als Item auf der Karte, 3-stufige Erkundung per Menü (kein Echtzeit-Timer), Belohnung = Forschungspunkte + 1 Tech.

#### A. `spielmodule/items.py` – Neuer Item-Typ "Alte Ruine"
```python
# ════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-VORLAGE: Neuer Item-Typ "Alte Ruine" (Julians Idee, vereinfacht)
# ════════════════════════════════════════════════════════════════════════════
#
# EINFACHSTE VERSION (ohne Echtzeit-Timer, nur Menü-Schritte):
# 1. Ruine ist ein Item auf der Karte (wie Goldvorkommen oder Kristall).
# 2. Beim Rechtsklick öffnet sich ein Menü mit 3 Erkundungsschritten.
# 3. Jeder Schritt kostet Ressourcen + verbraucht einen Tick.
# 4. Nach Abschluss: Ruine verschwindet, Forschungspunkte + 1 Tech freigeschaltet.
#
# So fügst du die Ruine hinzu:
# 1. Eintrag hier in ITEM_TYPEN anhängen (am Ende der Liste):
#    {"name": "Alte Ruine", "bild": "ruine.png", "farbe": (150, 100, 50),
#     "kuerzel": "R", "breite": 1, "hoehe": 1, "ressource": None, "menge": 0},
#    (ressource=None, weil die Ruine nicht einfach "abgebaut" wird, sondern erforscht)
# 2. Bild unter bilder/items/ ablegen (oder Platzhalter-Farbekreis nutzen).
# 3. In main.py beim Rechtsklick: Statt item_abbauen() ein Erkundungs-Menü öffnen.
# 4. Erkundungszustand pro Ruine speichern (z. B. item["stufe"] = 0, 1, 2, 3).
#
# WICHTIG: Die Ruine darf nicht mit item_abbauen() geerntet werden!
# Stattdessen braucht main.py eine eigene Logik für die 3 Stufen.
#
# Beispiel-Eintrag (auskommentiert, damit das Spiel läuft):
# {"name": "Alte Ruine", "bild": "ruine.png", "farbe": (150, 100, 50),
#  "kuerzel": "R", "breite": 1, "hoehe": 1, "ressource": None, "menge": 0},
```

#### B. `main.py` – Erkundungs-Logik beim Rechtsklick (Vorlage)
```python
# ════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-VORLAGE: Ruine erforschen (Julians Idee)
# ════════════════════════════════════════════════════════════════════════════
#
# Anstelle von item_abbauen() wird ein Erkundungs-Menü geöffnet:
#
# Stufen:
#   Stufe 0 → 1: Forschungstrupp ausbilden (Kosten: 5 Bewohner + 10 Energie)
#   Stufe 1 → 2: Zugang verschaffen (Kosten: 10 Stein, 5 Holz)
#   Stufe 2 → 3: Ruine erforschen (Kosten: 20 Nahrung + 15 Energie)
#   Stufe 3:   Abschluss → Forschungspunkte + 1 zufälliger Tech freigeschaltet
#
# Erkundungszustand: item["stufe"] = 0 (initial), 1, 2, 3 (fertig)
# item["schritt_tick"] = verbleibende Ticks für aktuellen Schritt
#
# Beispiel-Logik (als Kommentar in main.py beim Rechtsklick-Handler):
#
# if item_getroffen is not None and item_getroffen["name"] == "Alte Ruine":
#     # Ruine existiert noch nicht im Erkundungs-Zustand:
#     if "stufe" not in item_getroffen:
#         item_getroffen["stufe"] = 0
#     # Menü öffnen oder nächsten Schritt automatisch starten...
```

#### C. `ressourcen.py` – Kosten für Erkundungsschritte (optional)
```python
# ════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-VORLAGE: Kosten für Ruinen-Erkundung
# ════════════════════════════════════════════════════════════════════════════
#
# Als Dictionary für schnellen Zugriff:
RUINE_ERKUNDUNG_KOSTEN = {
    1: {"bevoelkerung": 5, "energie": 10},   # Schritt 1: Forschungstrupp
    2: {"stein": 10, "holz": 5},              # Schritt 2: Zugang
    3: {"nahrung": 20, "energie": 15},        # Schritt 3: Erforschung
}
RUINE_BELOHNUNG_FORSCHUNGSPUNKTE = 25       # Belohnung bei Abschluss
```

---

### 2. David: Kleinere Alternative (1 neue Planet-Ressource)

**Konzept:** Eine neue Ressource "Quarz" die nur auf einem bestimmten Planet vorkommt, ein neues Gebäude "Quarzschleifer" das sie verarbeitet, ein neues Item "Quarzvorkommen". Keine neuen Planeten, keine planet-gebundene Forschung.

#### A. `spielmodule/ressourcen.py` – Neue Ressource "Quarz"
```python
# ════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-VORLAGE: Neue Ressource "Quarz" (David, vereinfacht)
# ════════════════════════════════════════════════════════════════════════════
#
# 1. In ressourcen_dict (main.py) hinzufügen:
#    "quarz": 0,   # Startwert 0
#
# 2. In SPEICHER_BASIS hier hinzufügen:
#    "quarz": 200.0,
#
# 3. In RESSOURCEN_NAMEN hier hinzufügen:
#    "quarz": "Quarz",
#
# 4. In GEBAEUDE_ZUFRIEDENHEIT: Eintrag für Quarzschleifer-Gebäude (Index muss passen!)
```

#### B. `spielmodule/gebaeude.py` – Neues Gebäude "Quarzschleifer"
```python
# ════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-VORLAGE: Neues Gebäude "Quarzschleifer" (David, vereinfacht)
# ════════════════════════════════════════════════════════════════════════════
#
# 1. Eintrag in GEBAEUDE_TYPEN anhängen (am Ende!):
#    {"name": "Quarzschleifer", "bild": "quarzschleifer.png",
#     "farbe": (200, 100, 255), "kuerzel": "Q", "taste": "",
#     "breite": 1, "hoehe": 1},
#
# 2. Bild unter bilder/gebaeude/ ablegen.
#
# 3. Optional: In GEBAEUDE_KATEGORIEN unter Kategorie "2" (Erzeuger/Rohstoffe)
#    den neuen Index eintragen.
```

#### C. `spielmodule/ressourcen.py` – Wirtschaftsdaten für Quarzschleifer
```python
# ════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-VORLAGE: Wirtschaft für Quarzschleifer (David, vereinfacht)
# ════════════════════════════════════════════════════════════════════════════
#
# 1. Eintrag in GEBAEUDE_WIRTSCHAFT anhängen (gleicher Index wie Gebäude!):
#    {"baukosten": {"gold": 40, "energie": 15, "stein": 10},
#     "produktion": {"quarz": 3},
#     "verbrauch": {"energie": 2},
#     "personalbedarf": 1, "max_anzahl": None,
#     "freischaltung": None, "grosse_anlage": False},
#
# 2. In GEBAEUDE_ZUFRIEDENHEIT: Eintrag für Quarzschleifer hinzufügen
#    (gleiche Länge wie GEBAEUDE_WIRTSCHAFT!)
```

#### D. `spielmodule/items.py` – Neues Item "Quarzvorkommen"
```python
# ════════════════════════════════════════════════════════════════════════════
# FERIENPROJEKT-VORLAGE: Neues Item "Quarzvorkommen" (David, vereinfacht)
# ════════════════════════════════════════════════════════════════════════════
#
# 1. Eintrag in ITEM_TYPEN anhängen:
#    {"name": "Quarzvorkommen", "bild": "quarz.png", "farbe": (200, 100, 255),
#     "kuerzel": "Q", "breite": 1, "hoehe": 1, "ressource": "quarz", "menge": 40},
#
# 2. Bild unter bilder/items/ ablegen.
```

---

## Zusammenfassung: Was ist machbar?

| Idee | Machbarkeit | Aufwand | Empfehlung |
|------|------------|---------|------------|
| Julian: Alte Ruinen (vereinfacht) | ✅ Machbar | Mittel | Perfekt für Ferien |
| David: 1 neue Planet-Ressource | ✅ Machbar | Niedrig | Gute Einstiegs-Aufgabe |
| David: Voller Planet mit Forschung | ❌ Nein | Sehr hoch | Zu groß für 2 Wochen |

---

Soll ich diese Templates in die entsprechenden Dateien einbauen, sobald du in den Act-Modus wechselst? Oder möchtest du zuerst noch etwas anpassen?