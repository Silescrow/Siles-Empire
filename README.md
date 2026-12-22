# SILES EMPIRE (früher Earth Empire)

> **Für Claude (beide Accounts):** Regeln, Entwicklungsstand und „Zuletzt gemacht“ stehen in [WICHTIG.md](WICHTIG.md) – vor jeder Arbeit lesen, danach ergänzen.

Echtzeit-Strategie fürs Handy im Browser: Führe dein Volk von der Steinzeit bis in die Zukunft. Hier liegen alle Dateien, die das Spiel benutzt, und je Version eine Code-Sicherung.

**Online spielen:** https://silescrow.github.io/SilesEmpireGithub/

Gleiche 10 Ordner bei allen Spielen von Silescrow – leere Ordner enthalten nur eine LIESMICH.md.

| Ordner | Inhalt |
|---|---|
| `01. Hauptmenü und App` | Cover, Ladebildschirm, `App/` (App-Symbole, Manifest), `WhatsApp/` (Bilder für die Gruppe) |
| `02. Spielplan und Texte` | Spielplan, Bild- und Icon-Prompts, `Übersetzung Werkzeug/` (bau2.py, addkeys.py, Sprachlisten), `Modell Werkzeug/` |
| `03. 3D Modelle` | nach Epochen: `01. Steinzeit` … `10. Zukunft` (Dateinamen wie im Spiel) |
| `04. Figuren` | `Könige/` (je Epoche ein König pro Land), `Figuren Vorlagen/` |
| `05. Bilder und Grafiken` | `Epochen Fenster/`, `Feld Texturen/`, `Minimap/`, `Straßen/` |
| `06. Icons und Symbole` | `Epochen Icons/`, `Antike Icons/`, `Rohstoff Icons/`, `UI Symbole/`, `Glaube und Heiler/`, `Baumenü/`, `Lieferung/`, `Werkzeuge/` |
| `07. Musik` | Menü- und Spielmusik |
| `08. Geräusche und Stimmen` | Liste der Spielgeräusche |
| `09. Alt und Reserve` | `Reserve Modelle/` |
| `10. Alle Versionen` | nur die neueste Code-Sicherung (`SilesEmpire V1.x Code.zip`, inkl. PC-Fassung) |

PC-Fassung (Installer, gleiche Version wie das Spiel): https://github.com/Silescrow/SilesEmpireGithub/releases/latest

## Stand

Aktuell: **V3.1** – Die Antike ist freigeschaltet: Aufstieg aus der Steinzeit oder direkt in der Antike starten. V3.0: Großer Antike-Test: Computergegner repariert, er landet jetzt auch übers Meer; Schiffe finden sicher durch enge Küsten (Antike noch gesperrt). V2.9: Triere und Transportschiff für die Antike (noch gesperrt): Rammen, Beschießen, Truppen übers Meer bringen. V2.8: Belagerung mit Physik für die Antike (noch gesperrt): Werkstatt, Katapult, Balliste, Rammbock, Belagerungsturm, Mauern stürzen stückweise ein. V2.7: 195 Antike-Könige (für jedes Land einer). V2.6: Steinmauer, Stadttor mit Fallgitter, Tempelpriester und Heiler für die Antike (noch gesperrt); schmale Tore sind nie mehr zugestellt. V2.5: Feuerschale ganz klein (kniehoch, kleine Flamme), passt an Wege. V2.4: Gefallene liegen auf der Seite und verwesen, bevor sie verschwinden; realistischeres Blut; Pferd ohne Reiter läuft ins eigene Land; Boote fahren nicht mehr über Land. V2.3: Pferd und Reiter mit eigenem Leben: Reiter fällt vom Pferd (Pferd läuft in den Stall), totes Pferd bricht zusammen und der Reiter kämpft zu Fuß weiter; Gefallene bleiben liegen; Arena, Rathaus, Bauernhof, Feld auf 2×2 Kacheln. V2.2: Kachelsystem (Gebäude rasten auf 5×5-m-Kacheln ein, Stadtzentrum und Pferdestall belegen 2×2), neuer Pferdestall (12 Pferde), Reiter beschleunigen von selbst (Trab → Galopp) und bremsen vor dem Ziel. V2.1: Echtes Pferde-Skelett (Schulter/Hüfte, Knie, Fessel, Huf, Hals, Kopf, Schweif) mit Galopp und Schritt; neue Reiter-Modelle; Pferde im Gehege erst ohne, dann mit Sattel; 4 Pferde pro Gehege; nur so viele Reiter wie Pferde. V2.0: Reiter-Galopp neu: Pferdebeine laufen sauber vor und zurück (Meshys Skelett war für Menschen gebaut). V1.9: Pferde im Viehgehege, Reiter brauchen ein Pferd. V1.8: Reiter mit echter Galopp-Animation (Meshy). V1.7: Reiter-Galopp repariert. V1.6: Pferdebeine laufen mit. V1.5: Reiter (Speerreiter, Bogenreiter) für die Antike. V1.4: Antike wieder gesperrt, bis sie fertig ist. V1.3: Antike-Krieger: Legionär, Hoplit, Bogenschütze. V1.2: Tastatur und Xbox-Controller. V1.1: keine Mods. PC-Fassung baut sich automatisch mit gleicher Version (Spiel-Repo, Ordner PC-Fassung/).
