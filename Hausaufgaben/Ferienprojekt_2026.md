# Ferienprojekt: Dein eigenes Terra-Nova-Mini-Update

**Abgabe:** am ersten Unterrichtstermin nach den Ferien
**Name:** ___________________________
**Partner/in (optional):** ___________________________
**Gespielte Spielregel:** ___________________________
**Gespielte Spielzeit:** ___________________ Minuten
**Arbeitszeit am Projekt:** ___________________ Stunden

---

## Deine Entscheidung

Du entscheidest selbst, was du am Spiel verbessern oder ergänzen möchtest.
Es gibt keine Pflicht-Auswahl aus einer festen Ideensammlung. Wichtig ist,
dass dein Vorschlag in den Ferien als **eine kleine, vollständige Änderung**
umsetzbar ist und das Spiel danach weiterhin funktioniert.

Du kannst allein oder mit einer Partnerin/einem Partner arbeiten. Bei einer
Teamarbeit muss jede Person ihren eigenen Beitrag erklären können.

Das Projekt hat vier Teile mit je 100 Punkten, insgesamt 400 Punkte.

| Aufgabe | Thema | Max. Punkte |
|:--------|:------|:-----------|
| 1 | Idee planen und freigeben lassen | 100 |
| 2 | Mini-Update umsetzen | 100 |
| 3 | Testen und vorstellen | 100 |
| 4 | Das eigene Handbuch-Kapitel ausfüllen | 100 |
| **Gesamt** | | **400** |

### Ideen als Beispiele

Die Beispiele sind nur Anregungen. Du darfst auch eine eigene Idee vorschlagen.

- Ein neues Gebäude mit Bild, Kategorie, Kosten und Produktion
- Eine übersichtlichere Anzeige oder eine hilfreiche Bedienungsverbesserung
- Ein kleines Ereignis, Missionsziel oder Spielelement
- Eine grafische Verbesserung, zum Beispiel an Terrain oder Gebäuden
- Eine Optimierung, bei der du vorher und nachher eine Messung vergleichst
- Ein Fehler, den du nachvollziehbar findest und behebst

---

## Aufgabe 1: Idee planen und freigeben lassen (100 Punkte)

Stelle deine Idee in der nächsten Unterrichtsstunde kurz vor. Kläre mit der
Lehrkraft, ob sie für die Ferien realistisch und ausreichend klein ist.
Beginne erst nach der Rückmeldung mit der Umsetzung.

| Planung | Deine Antwort |
|:--------|:--------------|
| Was möchtest du ändern oder ergänzen? | |
| Welches Problem löst deine Idee oder was wird dadurch besser? | |
| Welche Dateien oder Spielbereiche könnten betroffen sein? | |
| Woran erkennt man am Ende, dass es funktioniert? Nenne genau drei Prüfpunkte. | |
| Welchen vorhandenen Test willst du verwenden oder welchen kleinen Test brauchst du? | |

**Freigabe / Rückmeldung der Lehrkraft:** _______________________________

---

## Aufgabe 2: Dein Mini-Update umsetzen (100 Punkte)

Arbeite in kleinen Schritten. Ändere nur, was zu deiner freigegebenen Idee
gehört. Verschiebe oder lösche keine vorhandenen Projektdateien. Behalte eine
Kopie des ursprünglichen Projekts, damit du bei einem Problem zurückgehen
kannst.

Dein Update soll:

- im Spiel oder in einem passenden Test nachvollziehbar funktionieren,
- zu den bestehenden Modulen und Bedienregeln passen,
- keine anderen wichtigen Funktionen unbeabsichtigt beschädigen,
- bei Bedarf eine eigene Grafik oder andere benötigte Datei enthalten.

Die Kommentare mit „Ferienprojekt-Hilfe“ in `main.py`,
`spielmodule/gebaeude.py`, `spielmodule/ressourcen.py` und `tests/check.py`
zeigen Beispiele für Erweiterungspunkte. Sie sind Orientierung, keine
vorgegebene Projektidee: Du darfst einen anderen Teil des Spiels wählen.

Wenn deine Idee während der Umsetzung deutlich größer wird, stoppe und
besprich eine kleinere Variante.

| Umsetzung | Deine Antwort |
|:----------|:--------------|
| Was hast du tatsächlich umgesetzt? | |
| Welche Dateien hast du geändert oder neu erstellt? | |
| Was war anders als in deinem Plan? | |

---

## Aufgabe 3: Testen und vorstellen (100 Punkte)

Führe `python tests/check.py` aus und starte mindestens einen passenden
Einzeltest, zum Beispiel `python tests/test_boden.py` oder
`python tests/test_fortgeschritten_panels.py`. Starte außerdem das Spiel mit
`python main.py` und prüfe deine Änderung dort, wenn sie im Spiel sichtbar
oder bedienbar ist.

| Prüfung | Ergebnis / Beobachtung |
|:--------|:-----------------------|
| Verwendeter Einzeltest | |
| Ergebnis von `python tests/check.py` | |
| Was hast du im Spiel geprüft? | |
| Was würdest du bei mehr Zeit noch verbessern? | |

Bereite eine kurze Vorstellung von etwa **3 Minuten** vor. Erkläre deine
Ausgangsidee, deine Änderung, die betroffenen Dateien und deine Testergebnisse.
Eine Bildschirmaufnahme oder ein Screenshot kann helfen, ist aber nicht
verpflichtend.

---

## Aufgabe 4: Dein Handbuch-Kapitel ausfüllen (100 Punkte)

Ergänze das Handbuch zu deinem Projekt in deiner eigenen Datei:

- David bearbeitet `Dokumentation/Handbuch David.md`.
- Julian bearbeitet `Dokumentation/Handbuch Julian.md`.

Ersetze in deiner Vorlage `Kapitel X` und `Themen X` durch einen passenden
Kapiteltitel und die wirklichen Themen. Schreibe ein verständliches,
vollständiges Kapitel zu deinem Mini-Update. Erkläre darin:

1. Was dein Update macht und welchen Nutzen es hat.
2. Wie man es im Spiel verwendet oder erkennt.
3. Welche wichtigen Dateien dazugehören und wie du es getestet hast.

Schreibe in eigenen Worten, damit ein anderer Schüler dein Kapitel zum
Verstehen oder Ausprobieren benutzen kann. Prüfe, dass die Anleitung mit
deinem fertigen Projekt übereinstimmt.

**Wichtig:** Bearbeite nur dein eigenes Schüler-Handbuch. Das
Lehrkräfte-Handbuch `Dokumentation/Handbuch Mike.md` wird nicht bearbeitet.
`Dokumentation/Handbuch.md` ist das gemeinsame Endprodukt; es wird später
zusammen mit der Lehrkraft ergänzt.

| Handbuch | Deine Antwort |
|:---------|:--------------|
| Welches eigene Handbuch hast du ergänzt? | |
| Wie lautet dein Kapiteltitel? | |
| Was kann ein anderer Schüler mit deinem Kapitel lernen oder ausprobieren? | |

---

## Bewertung (400 Punkte)

| Aufgabe | Worauf wird geachtet? | Max. Punkte | Deine Punkte |
|:--------|:----------------------|:-----------|:-------------|
| 1 | Eigene Idee, sinnvoller Umfang, drei klare Prüfpunkte und passende Planung | 100 | ______ |
| 2 | Funktionierende Umsetzung, verständliche Änderungen und eigener Beitrag | 100 | ______ |
| 3 | Tests, Spielprüfung, nachvollziehbare Vorstellung und ehrliche Rückschau | 100 | ______ |
| 4 | Eigenes Handbuch-Kapitel ist vollständig, verständlich und stimmt mit dem Projekt überein | 100 | ______ |
| **Gesamt** | | **400** | **______** |

Bei einer Teamarbeit werden Planung und Ergebnis gemeinsam bewertet. Die
Erklärung des eigenen Beitrags wird für jede Person einzeln berücksichtigt.

## Abgabe-Checkliste

- [ ] Meine Änderung lässt sich starten oder mit einem passenden Test prüfen.
- [ ] Ich habe `python tests/check.py` ausgeführt und das Ergebnis notiert.
- [ ] Ich kann erklären, welche Dateien ich geändert habe und warum.
- [ ] Ich kann meinen eigenen Beitrag erklären.
- [ ] Ich habe mein eigenes Schüler-Handbuch ausgefüllt.
- [ ] Ich habe die geänderten Dateien und benötigte neue Grafiken beigefügt.
