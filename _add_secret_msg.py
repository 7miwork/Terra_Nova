with open("main.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

# Find the line with ziel_zeichnen()
target_idx = None
for i, line in enumerate(lines):
    if "ziel_zeichnen()" in line and i > 2370:
        target_idx = i
        break

if target_idx is not None:
    # Insert before ziel_zeichnen()
    new_lines = lines[:target_idx] + [
        "    # FERIENPROJEKT-EASTER-EGG: Geheime HUD-Meldung\n",
        "    if EASTER_EGG_SECRET_MESSAGE:\n",
        "        _schrift_easter = pygame.font.Font(None, 28)\n",
        '        _text = _schrift_easter.render(\n',
        "            \"Frohe Ferien! Entdecke die Easter Eggs im Code!\", True, (255, 215, 0))\n",
        "        _text_rect = _text.get_rect(\n",
        "            center=(BILD_BREITE // 2, BILD_HOEHE - 40))\n",
        "        fenster.blit(_text, _text_rect)\n",
    ] + lines[target_idx:]
    
    with open("main.py", "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("SUCCESS: Secret message added to main.py")
else:
    print("Could not find ziel_zeichnen() line")