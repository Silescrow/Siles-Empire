# Umzug der Silescrow ID auf das Firebase-Projekt silescrow-id (vorbereitet, NICHT online)

`silescrow.js` in diesem Ordner ist fertig und mit `__SC_FB_MOCK` getestet. Sie ersetzt später `silescrow.js` im Spiel-Repo.

**Darf erst online gehen, wenn alles davon stimmt:**
1. Erdal hat im Projekt `silescrow-id` eine eigene Web-App „Siles Empire“ angemeldet → `@@BUCKET@@`, `@@SENDER@@`, `@@APPID@@` in `CFG` ersetzen (nicht die appId vom Siles Upscaler nehmen).
2. Die gemeinsamen Firestore-Regeln (macht der Cup-Chat) sind veröffentlicht. Nötig: `namen` ohne Anmeldung lesbar, `spieler/<uid>` und `namen/<name>` für angemeldete Konten, `spiele/<spiel>/…`.
3. Der Silescrow Cup geht **gleichzeitig** online (gleicher App-Name `silescrow-spiele`, gleiches `scKonto`).

Danach „Firebase Regeln.md“ auf `silescrow-id` anpassen und diesen Ordner löschen.

**Für den Cup wichtig (gleiches Verhalten):** App-Name `silescrow-spiele` · nach dem Anmelden ohne `spieler/<uid>` erst Online-Namen wählen lassen · in `scLogin` nur eine 6-stellige PIN merken, nie ein richtiges Passwort · Registrierung braucht keine anonyme Anmeldung mehr.
