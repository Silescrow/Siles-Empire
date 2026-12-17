# WICHTIG – Siles Empire

Diese Datei liest jeder Claude-Account **vor jeder Arbeit** an Siles Empire – und trägt danach unter „Zuletzt gemacht“ ein, was er gemacht hat.

## Regeln für BEIDE Claude-Accounts (gilt für alle Spiele von Erdal / GitHub „Silescrow“)
Erdal arbeitet gleichzeitig mit **zwei Claude-Pro-Accounts** an seinen Spielen. Ihr arbeitet zusammen – diese Datei ist euer gemeinsames Gedächtnis. Mit Erdal immer **Deutsch** reden.

**Aufbau – jedes Spiel hat zwei Repos (Siles Empire zusätzlich eine PC-Fassung):**
- **Spiel-Repo** (Name + „Github“, z. B. SilesmonGithub): Version zum Spielen über GitHub Pages `https://silescrow.github.io/[Repo-Name]/`, nur die nötigen Spieldateien, Hauptdatei immer `index.html`.
- **Backup-Repo** (nur der Name, z. B. Silesmon): alle Dateien in **denselben 10 Ordnern bei JEDEM Spiel** (leere Ordner mit LIESMICH.md „noch leer“; Besonderes in Unterordnern; Namen mit Punkt, Leerzeichen, echten Umlauten; Dateinamen mit Leerzeichen statt Unterstrichen):
  `01. Hauptmenü und App` · `02. Spielplan und Texte` · `03. 3D Modelle` · `04. Figuren` · `05. Bilder und Grafiken` · `06. Icons und Symbole` · `07. Musik` · `08. Geräusche und Stimmen` · `09. Alt und Reserve` · `10. Alle Versionen` (**nur die neueste Version** – neue hochladen, die vorige dort löschen). Dazu README.md mit Übersicht und Spielplan in `02.`
- **PC-Fassung** (nur Siles Empire: SilesEmpireDesktop): baut per GitHub Actions die Installationsdatei (Releases), nimmt das Spiel immer aus SilesEmpireGithub, Original-Modelle 1:1 in models_hd/.

**Spiele:** Siles Empire (SilesEmpireGithub + Siles-Empire + SilesEmpireDesktop) · Silesmon (SilesmonGithub + Silesmon) · Silescrow Cup (SilescrowCupGithub + Silescrow-Cup) · Siles Island (SilesIslandGithub + Siles-Island). **Spiele nie mischen.**

**Arbeitsweise:**
1. Vor jeder Änderung den **neuesten Stand aller Repos des Spiels holen**, diese Datei lesen und die aktuelle Version prüfen. **Nichts überschreiben, nichts löschen, kein Force-Push.** (Einzige Ausnahme: die vorige Version in „10. Alle Versionen“.)
2. Hat sich kurz vorher etwas geändert (vom anderen Account), **Erdal zuerst Bescheid geben**, was neu ist.
3. Bei jedem Update die **Version einen Schritt erhöhen** (Siles Empire und Siles Island in 0,1-Schritten, Silesmon und Silescrow Cup in 0,01-Schritten – die aktuelle Version steht unten).
4. Bei jedem Update **beide Repos** aktualisieren: Spiel im Spiel-Repo, Backup im Backup-Repo (neue Version in „10. Alle Versionen“ hochladen und die vorige dort löschen, README und Spielplan anpassen).
5. **Nach jeder Arbeit unten bei „Zuletzt gemacht“ eintragen** (Datum, Uhrzeit, Version, was geändert wurde, was als Nächstes kommt) – in BEIDEN Repos des Spiels die gleiche WICHTIG.md.
6. Ein neues Spiel bekommt von Anfang an genau diesen Aufbau.

---

# Projekt-Notizen, Entwicklungsstand und „Zuletzt gemacht“ (bisher in CLAUDE.md – hier weiterführen)

# ⚠️ WICHTIG – ZUERST LESEN (Siles Empire)

**Bevor du irgendetwas am Spiel änderst: lies `02. Spielplan und Texte/PLAENE ZUKUNFT.md` (Übersicht) und `02. Spielplan und Texte/Spielplan.md` (ausführlich).**
Dort stehen alle Regeln und Entscheidungen des Nutzers. Neue Entscheidungen immer dort eintragen.

Kurz die wichtigsten Regeln:
- Mit dem Nutzer immer **Deutsch** reden, Spiel-Link https://silescrow.github.io/SilesEmpireGithub/ ganz oben, echte Screenshots schicken
- Nichts darf sich überlagern, keine Fenster zum Scrollen, kein sichtbarer Verweis auf andere Spiele
- **Versionen (Stand 11.12.2026):** Spiel-Repo beginnt mit einem Commit „Siles Empire V1.0“. **Jedes Update +0.1: V1.1, V1.2 …** – je ein Commit „Siles Empire V1.x“, Anzeige „Version 1.x · Early Access“ im Menü. Aktuell **V1.0** – allererste offizielle Version (11.12.2026, 17:00); alles davor war Test. Nächstes Update = V1.01
- **10 Sprachen** (de, en, tr, zh, ru, fr, pl, es, pt, ja): jeder neue sichtbare Text in alle Sprachen; Fenster auf 740×360 und auf Russisch prüfen (kein Scrollen, nichts abgeschnitten)
- Icons: dem Nutzer einen englischen Prompt geben, er macht sie mit Gemini
- **Tempo (Nutzer, 12.12.2026) – so lassen:** Bürger 2,23, Krieger 2,16–2,3 (WALK_K .72, V1.2: Nutzer wollte 10 % langsamer), Kinder 1,66, Ochse 1,6, Floß 2,0, Wege +50 %. **Schiffe später gemächlich, keine „Speedboote“:** Galeere 2,6 · Kogge 2,8 · Segel-/Piratenschiff 3,0 · Dampfschiff 3,4 · Motorschiff 4,0 · Schnellboot 5,0 (erst Moderne). Reiter ab Antike ~1,5–1,7× Fußsoldat (3,7–4,2).
- **Antike bleibt gesperrt**, bis sie komplett fertig ist
- Vor dem Einbauen erst sagen, was geplant ist; Assets zuerst hier im Backup-Repo sichern; vorher immer den neuesten Stand holen

## ORDNER IM BACKUP (neu sortiert 14.12.2026 – Namen mit Leerzeichen, keine Unterstriche)
| Ordner | Inhalt |
|---|---|
| 01. Hauptmenü und App | Menü- und Ladebilder, App (Symbole, Manifest), WhatsApp-Bilder |
| 02. Spielplan und Texte | Spielplan, PLAENE ZUKUNFT.md, Prompts, Firebase-Regeln, Übersetzungs-Werkzeug |
| 03. 3D Modelle | Original-Modelle je Epoche (01. Steinzeit … 10. Zukunft), große in Teilen zu 95 MB |
| 07. Musik | alle Lieder |
| 08. Geräusche und Stimmen | Geräusche |
| 06. Icons und Symbole | UI-Symbole, Rohstoff-, Epochen-, Antike-Icons, Baumenü, Werkzeuge, Lieferung, Glaube und Heiler |
| 04. Figuren | Königs-Porträts, Figuren-Vorlagen |
| 05. Bilder und Grafiken | Feld-Texturen, Straßen, Minimap, Epochen-Fenster, Weltkarte-Landmaske |
| 09. Alt und Reserve | alte Meshy-Bäume/Palme/Busch, alte Earth-Empire-Bilder, Reserve-Modelle |
| 10. Alle Versionen | Nur die neueste Code-Sicherung als Zip (aktuell SilesEmpire V1.6 Code.zip); bei jedem Update die neue Zip hochladen und die vorige löschen |
**Regeln:** neue Dateien/Ordner immer mit Leerzeichen benennen, Ordner mit Nummer und Punkt („03. 3D Modelle“, „01. Steinzeit“) und mit echten Umlauten (ä, ö, ü, ß – z. B. „08. Geräusche und Stimmen“). Backup ist ≈12 GB – nie komplett klonen: `git clone --depth 1 --filter=blob:none --sparse …` und Änderungen ohne Herunterladen machen (Index bearbeiten, `write-tree`/`commit-tree`).

## STAND / WO ES WEITERGEHT
- **17.12.2026, 12:45 – Aufgeräumt (Wunsch von Erdal: nichts Unnötiges, nur Doppeltes und Ersetztes gelöscht, nichts für spätere Epochen):** Backup: „09. Alt und Reserve/Bäume alt“ (alte Meshy-Bäume – das Spiel baut Bäume selbst aus Formen) und „Earth Empire Bilder“ (alter Name) gelöscht; „Reserve Modelle“ bleiben. Spiel-Repo: 6 doppelte Bilder gelöscht (ui/an_bt_leer/nein/ok = bt_an_…, ui/an_mk_handel/kaufen/verkaufen = mk_an_…), wurden nirgends geladen.
- **17.12.2026, 12:35 – „10. Alle Versionen“: nur noch die neueste Version** (Wunsch von Erdal: weniger Dateien, die letzte Version ist die wichtigste). Regel bei allen Spielen angepasst: neue Version hochladen, die vorige dort löschen. Hier gelöscht: SilesEmpire V1.0/V1.1/V1.3/V1.4/V1.5 Code.zip – übrig ist V1.6. LIESMICH.md im Ordner angepasst.
- **17.12.2026, 12:30 – Backup auf die einheitlichen 10 Ordner umgestellt** (bei allen Spielen gleich: 01. Hauptmenü und App · 02. Spielplan und Texte · 03. 3D Modelle · 04. Figuren · 05. Bilder und Grafiken · 06. Icons und Symbole · 07. Musik · 08. Geräusche und Stimmen · 09. Alt und Reserve · 10. Alle Versionen). Dateien nur verschoben (und einige Namen mit echten Umlauten), nichts gelöscht; README-Ordnertabelle neu. Am Spiel nichts geändert.
- **17.12.2026, 03:40 – V1.3 bis V1.6 (Antike, noch gesperrt):** V1.3 Antike-Aussehen (Baumenü-Bilder, Namen je Epoche, Bibliothek, Feuerschale, Feldherr, Kinder; Menschen + Fackeln werden beim Aufstieg getauscht) · V1.4 12 Antike-Forschungen, Rathaus (Steuern, +25 %, Grenzschutz), Arena · V1.5 Bauernhof + Felder (Raster, Wind, 4 Stufen) · V1.6 Hafen, Krieger-Namen. **Offen:** Krieger-Modelle (TRELLIS Hoplit/Schwertkämpfer/Bogenschütze), Reiter, Katapult, Transport-/Handelsschiff, dann „Go“. Eigener Modell-Verkleinerer: /tmp/tool/qem.c + glbconv.py (geht bei neuem Container verloren – Code steht im Spiel-Repo CLAUDE.md beschrieben). Hochladen ohne Checkout: /tmp/rel4.sh.
- **17.12.2026, 02:20 – Antike wird fertig gemacht:** neue TRELLIS-Modelle (Rathaus, Bibliothek, Feldherr, Junge, Mädchen, Feuerschale, Hafen, Arena, Transportschiff vorläufig) + Vorlage-Bilder + 40 Antike-Icons im Backup. Regeln: Spielplan „Entscheidungen 17.12.2026“. Quelle für Modelle jetzt TRELLIS (LIESMICH Antike). **Antike bleibt gesperrt bis „Go“.**
- **14.12.2026, 01:10 – neu V1.0 (Build 162):** wieder alles zu EINEM Commit „Siles Empire V1.0“ zusammengefasst (enthält V1.1: alle 10 Sprachen repariert + an). Im Backup liegt genau dieser Stand als einzige Sicherung „10. Alle Versionen/SilesEmpire V1.0 Code.zip“. **Nächstes Update = V1.1** (Commit + neue Zip-Sicherung im Backup dazulegen). **Backup neu sortiert in 10 Ordner mit Leerzeichen:** 01. Hauptmenü und App · 02. Spielplan und Texte · 03. 3D Modelle · 07. Musik · 08. Geräusche und Stimmen · 06. Icons und Symbole · 04. Figuren · 05. Bilder und Grafiken · 09. Alt und Reserve · 10. Alle Versionen.
- **V1.1 (14.12.2026, 01:00, Build 161) – alle 10 Sprachen wieder an:**
  - **Übersetzungs-Reparatur:** In zh/ru/fr/pl/es/pt/ja waren viele Übersetzungen VERRUTSCHT (alter Bau über Nummern; jemand hatte Texte in i18n_texte.js eingefügt). Neu: **/home/claude/werk/tx/bau2.py baut über den DEUTSCHEN TEXT** (src.txt für Teil 1–6, neu*.tsv/laender.tsv mit allen Spalten, Blöcke 16/17). **Nie wieder bau.py benutzen.** Neue Texte: TSV (de,en,tr,zh,ru,fr,pl,es,pt,ja) → `python3 addkeys.py X.tsv N` (nur en/tr) → Datei als werk/tx/neuNN.tsv ablegen → `python3 bau2.py`. Prüfung verrutschter Zuordnungen: /tmp/chk.js-Idee (Symbole/Zahlen/Länge gegen Englisch).
  - ≈330 fehlende Texte übersetzt (neu8–neu10.tsv), jetzt 2088/2088 in allen Sprachen. Prüfskript werk/tx2/scan2.js (Rest = Entwickler-Leistungstest + Kommentare).
  - Sprachen freigeschaltet (i18n.js NUR_DEUTSCH=false, „Coming soon“ in index.html entfernt).
  - Fensterprüfung Russisch (werk/shots/sprachen.js, L=4): Menü, Einstellungen, Spiel, Baumenü, Gebäude, Bürger, Forschung, Volk, Diplomatie, Markt, Weltkarte – ok. Behoben: Baumenü-Pfeile jetzt links/rechts neben den Karten (.bmwrap), Reiterzeile frei; Diplomatie mit 5–6 Ländern kompakt (.drows.tight); Wegkosten-Symbol so groß wie andere Kosten.
  - Nächstes Update V1.2.
- **14.12.2026, 00:15 – neu V1.0 (Build 160):** auf Wunsch des Nutzers wieder alles zu EINEM Commit „Siles Empire V1.0“ zusammengefasst, alte Versionen gelöscht. Enthält alles bis V1.3 unten (Baumenü 4 Reiter + Blättern, Forschungshütte, Wege 1 Stein/3 m, Baumenü-Bilder). **Nächstes Update = V1.1.** Build-Nummer läuft weiter.
- **V1.3 (14.12.2026, 00:15, Build 159):** Wege kosten 1 Stein je angefangene 3 m (30 m = 10 Stein, mind. 1). Nächstes Update V1.4. **In Arbeit:** fehlende Übersetzungen (≈260 Texte, Liste /home/claude/werk/tx2/liste.txt, Prüfskript scan2.js), danach Sprachen wieder freischalten (i18n.js NUR_DEUTSCH, index.html „Coming soon“).
- **V1.2 (14.12.2026, 00:15, Build 158):** Baumenü wieder 4 Reiter (Wohnen · Wirtschaft · Militär · Wege & Licht) in EINER Reihe; Wirtschaft blättert mit ‹ 1/3 › oben rechts (bpg-prev/next, .bpb). Karten je Seite passen sich der Breite an (G.bmPer = Breite/90, 3–6). Namen/Sperrgründe werden verkleinert statt umgebrochen (.bnm, fitTxt). **Ältestenhütte heißt jetzt Forschungshütte.** **Wege kosten Stein:** 1 Stein je angefangene 4 m (roadCost). Nächstes Update V1.3.
- **V1.1 (14.12.2026, 00:05, Build 157):** Baumenü: Wirtschaft geteilt in „Wirtschaft“ (Holzfäller, Förster, Jäger, Fischer, Viehgehege, Marktplatz) und „Bergbau“ (Steinmetz, Steinbruch, Goldsucher, Goldmine, Eisenmine); Ältestenhütte zu „Wohnen“. Jeder Reiter höchstens 6 Karten in einer Reihe, alle gleich groß (112 px hoch, Bild 62 px). Nächstes Update V1.2.
- **13.12.2026, 23:55 – neu V1.0:** auf Wunsch des Nutzers wieder alles zu einem Commit „Siles Empire V1.0“ zusammengefasst, alte Versionen auf GitHub gelöscht. **Nächstes Update = V1.1** (+0.1). Die Build-Nummer (v.txt, CUR_VER, ?v=b…) steigt trotzdem immer weiter (jetzt 156) – sonst erkennen Handys kein Update.
  - Enthalten ist alles aus `README_AENDERUNGEN.md` (Arbeit eines anderen Accounts 12./13.12.): Eroberung erst, wenn alle Einheiten+Gebäude weg sind; Entdecken nur noch als kurze Meldung, bei leerer Mine einmal „Sollen wir danach suchen?“; obere Leiste umgebaut; Angriff mit vielen Soldaten flüssiger; Baumenü mit Reitern und Gebäudebildern; Meldungen rechts unten; Bauen nur im eigenen Gebiet mit fertigem Stadtzentrum; **nur Deutsch spielbar** (andere 9 Sprachen grau, „Coming soon“, Test mit `?testlang`); Bündnisangebot liefert nur, was die KI wirklich hat; Markt-Angebote sind gesperrt (missingTxt sagt das).
  - **Build 155:** Die 21 Baumenü-Bilder `ui/bm_<gebäude>.png` fehlten auf GitHub (leere Rahmen) – aus den 3 Sprite-Bildern des Nutzers ausgeschnitten (Originale im Backup `07_Vorlagen_Bilder/Baumenue/`).
  - **Gesamtprüfung 13.12.:** Syntax aller JS ok; Spiel 5 Min. mit 6 KI-Ländern ohne JS-Fehler; Speichern/Laden ok; keine NaN-Positionen. Testskript /home/claude/werk/shots/smoke.js.
  - **Priorität laut Nutzer: Deutsch.** Andere Sprachen abgeschaltet, bis er es sagt.
- **12.12.2026, 03:15 – neu V1.0:** wieder alles zu einem Commit „Siles Empire V1.0“ zusammengefasst, alte Versionen gelöscht. Seit dem letzten V1.0 dazu: Fischerfloß fischt überall im Wasser (fishGround, offenes Wasser 70 %), Antippen aufs Wasser = dort fischen; ~3× mehr Fischschwärme an Küsten + Hochsee-Schwärme (700) in allen Meeren, Schwärme wachsen nach (G.fishRe), ferne Schwärme unsichtbar; Flöße mit eigenen Plätzen am Schwarm (boatSlot) und Ausweichen; Floß-Tempo 1,8; Menschen WALK_K .8 (Bürger 2,48), Ochse 1,6. **Ab jetzt jedes Update +0.1: V1.1, V1.2 …**
- **12.12.2026, 02:35 – neu V1.0:** wieder alles zu einem Commit „Siles Empire V1.0“ zusammengefasst, alte Versionen gelöscht. Neu drin: **Eisen als 5. Rohstoff** (intern metal, Anzeige „Eisen“, Icon ui/res_eisen.png; Eisenerz = Erz-Felsen mit silbernen Streifen, ironOreMat; **Eisenmine** auf Eisenerz, Steinhauer vom Steinmetz bauen ab, braucht Hartsteinhacke; Vorkommen je Land wie Gold, erschöpft → irgendwo auf der Welt neu; Markt 50 Gold/100; **Kriegshäuptling kostet 40 Eisen**). Neue einheitliche Rohstoff-Icons (alle 5 aus einem Gemini-Bild). Marktpreise Nahrung/Holz 30, Stein 40; Steuern Steinzeit für alle verdoppelt, Länder „normal“, Gebote bis 80 %, keine Tauschangebote; Gold/Eisen: ~Hälfte der Gebiete je Land; Inselländer zuerst Fallen + Fischerboote; Länder bauen Jäger-/Fischerhütte früh, sammeln anfangs Beeren; Lager 10.000. **Ab jetzt jedes Update +0.1: V1.1, V1.2 …**
- **12.12.2026, 01:40 – neu V1.0:** auf Wunsch des Nutzers wieder alles zu einem Commit „Siles Empire V1.0“ zusammengefasst, alte Versionen gelöscht (enthält alles bis V1.05 der anderen KI + Bau-Meldung: Ware im Marktangebot zählt nicht, Meldung nennt fehlende Menge und das Angebot). **Ab jetzt jedes Update +0.1: V1.1, V1.2, V1.3 …** – nächstes Update = V1.1. (für jede KI / jeden Account – zuerst lesen!)
- **V1.0 = die allererste offizielle Version des Spiels (11.12.2026, 18:20). Alles davor war Test** und wurde auf Wunsch des Nutzers gelöscht – auf GitHub gibt es nur den einen Commit „Siles Empire V1.0“. Menü: „Version 1.0 · Early Access“. Nächstes Update = V1.1 … (jedes Update +0.1 als eigener Commit: V1.1, V1.2 …). Alte Versionen nur löschen/zusammenfassen, wenn der Nutzer es ausdrücklich sagt.
- **Zuletzt (in V1.0 enthalten):**
  - Hütte max. 6 Bewohner: Grundwert 5 (BUILD.house.pop), Forschung „Feuer hüten“ +1.
  - Kein Gedränge beim Sammeln: feste Arbeitsplätze rund um Fels/Baum/Busch (gatherSlot/slotPos, Ringe 6/10/14/18/22, r.sl); ab 12 Leuten an einem Rohstoff nimmt man den gleichen in der Nähe (cmdGather). Eigene Leute weichen sich aus (Separation): Laufende schlüpfen rechts vorbei, Herumstehende machen seitlich Platz, Arbeitende werden nicht weggeschoben.
  - Kein Kreiseln: Wegpunkt aus 0,3 m erreicht, Drehen begrenzt (followPath 9 rad/s, Arbeiten 6 rad/s), u.wkR = arbeitet schon (kein Abbruch durch Schubser).
  - Schutz gegen weißen/schwarzen Bildschirm: freeCell() lehnt NaN ab, updateWorker repariert ungültige Position/Blickrichtung, updateCam setzt ungültige Kamera zurück. (Nutzer hatte nach Update + „Weiterspielen“ hell → schwarz; im Test nicht nachstellbar – falls wieder: Spielstand localStorage ee_save_v1 prüfen.)
  - Musik: immer nur EIN Lied (startTrack), 2 neue ruhige Lieder r6/r7 zuerst (NEWC), dann alte (OLDC).
  - Tests: /home/claude/werk/shots/stau.js (15/60 Steinmetze), busch3.js (Drehen am Busch), lauf.js (Spiel + Speichern/Laden).
- **V1.05 (12.12.2026, 01:40) (jetzt in V1.0 enthalten):**
  - Neue Vorkommen wachsen nach (natureSpawn in updateRespawn): alle 3–6 Min. prüft die Natur Gold und Stein; weniger als 85 % vom Anfang (G.dep0, gespeichert sv.d0) → 1 neue Fundstelle (unter 50 % → 2), sonst mit 1/3 Chance trotzdem eine. Zufälliger Ort an Land, nicht an Gebäuden; Gold-Einträge (nat) dürfen auch außerhalb der Länder-Gebiete landen. Man muss sie wie alle Vorkommen erst entdecken. Test natur.js.
- **V1.04 (12.12.2026, 01:30):**
  - Volk war zu schnell unzufrieden: Grundlaune 62 → 66, Steuer-Laune [keine,niedrig,normal,hoch] = [+12,+8,+4,−14] (vorher +12,+6,0,−30). Alles erfüllt + niedrige Steuern = 74 „begeistert“, normal = 70, hoch = 52 „zufrieden“. Test volk.js (43 Erwachsene, 5 Krieger, volle Nahrung). Falls weiter Klagen: Screenshot vom Volk-Fenster geben lassen (welches Bedürfnis rot ist).
- **V1.03 (12.12.2026, 01:20):**
  - **Vorkommen muss man entdecken:** r.kn0 = Felsen/Golderz ist bekannt, sobald ein eigener Bürger/Krieger <13 m war oder es <20 m an einem eigenen Gebäude liegt (knowTick jede Sekunde; erster Durchlauf still; gespeichert als sv.kn). Unbekannt antippen → „noch nicht erkundet – schick einen Bürger hin“.
  - **Entdeckung meldet sich** (discovered): „Mein Herr, wir haben Golderz entdeckt! 73 m östlich vom Dorf · reich · ~4200 Gold. Sollen wir dort eine Goldmine bauen?“ (Ansehen / Ignorieren / Ja, bauen) – nur wenn Goldsucherhütte bzw. Steinmetz schon da sind und höchstens alle 40 s je Art, sonst kurze Meldung. „Ja“: fehlt die Forschung → Hinweis; fehlt Goldsucherhütte/Steinmetz → wird zuerst gebaut; sonst Mine anlegen (mineGo).
  - **Mine leer:** nur schon bekannte Vorkommen werden vorgeschlagen (nearestKnown). Kennt man keins → Fenster „Wir wissen nicht, wo das nächste Golderz ist. Die Goldsucher suchen eins und melden sich.“ (OK / Heimholen); die Arbeiter suchen selbst (prospectStep/prospectTick: 12-m-Schritte immer weiter hinaus, bis 160 m), Goldsucher melden nur Gold, Steinhauer nur Stein. Test mine3.js: Fund nach ~100 s.
  - Ergiebigkeit gilt je Fundstelle (8-m-Feld), nicht je einzelnem Felsen. 21 neue Texte in 10 Sprachen (Chunk 17).
- **V1.02 (12.12.2026, 01:00):**
  - **Steinbruch/Goldmine Pflicht:** Stein nur aus dem Steinbruch, Gold nur aus der Goldmine – Felsen/Golderz selbst kann niemand abbauen (needMine(r) in canGather/canGatherQuiet/cmdGather/nearestRes; nearestRes(...,dep=1) sucht Vorkommen). KI baut Steinbruch/Goldmine gleich nach Steinmetz/Goldsucherhütte. Tutorial: neuer Schritt „Baue einen Steinbruch auf einen Felsen“ nach dem Steinmetz.
  - **Ergiebigkeit zufällig je Vorkommen** (mineQ aus Position + Weltseed): Stein 600–10000, Gold 300–8000 (MINE_RANGE), Abbau-Tempo 60–150 % (mineSpeed); Stufen sehr arm/arm/mittel/reich/sehr reich (mineWord). b.mineQ/b.mineMax beim Bauen vom Vorkommen übernommen, gespeichert (mq/mx). Felsen/Golderz/Mine antippen → resTipText; Minenfenster zeigt „X / Y übrig · reich, Abbau 128 %“.
  - **Mine leer → Arbeiter fragen** (mineAsk): „Mein Herr, die Goldmine ist leer! Das nächste Golderz: 154 m südöstlich · reich · ~3800 Gold. Sollen wir dorthin gehen und eine Goldmine bauen?“ Knöpfe „📍 Ansehen“ (nur Kamera, Fenster bleibt), „Ignorieren“, „Ja, hingehen“ (mineGo: Mine wird angelegt, bis 3 freie Bürger bauen, Arbeiter warten dort und fangen danach an). Kein bekanntes Vorkommen → sie suchen und fragen beim Fund genauso (prospectFound). showNote hat jetzt optional einen 3. Knopf (look/onLook).
  - 42 neue Texte in allen 10 Sprachen (Chunk 16).
- **V1.01 (12.12.2026, 00:40):**
  - Kein Karussell mehr: beim Ausweichen „Absprache“ – man weicht zu der Seite aus, auf der der andere NICHT steht; nur bei genauem Gegenverkehr beide nach rechts; kurz vor dem Ziel (<1,6 m) kein Ausweichen (Separation in der Einheiten-Schleife). Test karussell.js: vorher 5 von 20 drehten endlos, jetzt alle in 4 s am Ziel.
  - Kamera „Folgen“ auch beim Floß: Knopf „Folgen“ im Floß-Fenster (data-a bt-follow), followCam/tpHud/tpHudName können Floß (u.boat). „Zur Hütte“ hat jetzt das Fischer-Symbol; Floß-Name im Bild nicht mehr abgeschnitten (gnm lg). Testhook EEGame.dev.move(u,x,z,used).
- **Antike bleibt gesperrt** (ERA_OPEN), bis der Nutzer ausdrücklich „Go“ sagt.
- Zwei Accounts arbeiten am Spiel: **vor jeder Arbeit `git fetch` und auf den neuesten Stand bauen** (beim letzten Mal hatte der andere Account schon neu zusammengefasst – Änderungen wurden per cherry-pick zusammengeführt).
- Zuletzt gemacht (Claude, 11.12. nachmittags):
  - Weltkarte aufgeräumt: Ebenen-Knöpfe links (Truppen / Handelsrouten / nur ich+Verbündete, Icons ui/bm_*.png, Einstellung in localStorage `ee_bmlay`); ganze Welt (Zoom < 2,2) = ein Wappen je Land am Stadtzentrum; hineingezoomt Gruppen – wer keinen Platz findet, wird ein kleiner Punkt; Ringe = Beziehung; Beschriftungen nur wo Platz ist; Kontinent-Namen weichen Figuren und Knöpfen aus; Liste rechts antippen = hinspringen.
  - Mehr Platz: Hütte 6 Bewohner (5 + Feuer 1), Stadtzentrum 1000 und Lager 3000 je Rohstoff (storeCap), Kriegerhütte 50 Krieger (MIL_PER_B), Steinbruch/Goldmine 50 Arbeiter (MINE_CAP). Holzfäller-/Jägerhütten haben kein Limit.
  - Angriffsmusik auch bei Musik = 0 (warBus in audio.js, dann mit Geräusch-Lautstärke).
  - Lieferung/Handel: Liefer-Fenster (Weg + Begleitschutz), Begleitschutz-Gebühr 5 Gold/Krieger, Transportgebühr je Weg (TR_FEE), Wunsch-Weg beim Kauf (Aufschlag), Raub, „bezahlt wird nur, was ankommt“, KI liefert bevorzugt per Floß, Länder um Fischerhütte bitten (askDock).
  - Der andere Account hat u. a. Stadtzentrum 10 Bewohner und ein Liefer-Fenster für eingehende Ware (recvAsk) gebaut.
- Noch offen / testen: „Fischerhütte erbitten“ im echten Spiel; Weltkarte im echten Spiel mit vielen Ländern ansehen; Kredit unter Verbündeten; Träger zu Fuß umlenken; Abladen mit Hinein-/Herausgehen am Lager.
- **PC-Fassung (SilesEmpireDesktop) ist EINGEFROREN**, bis der Nutzer sie freigibt (letzter Build: Installer mit 10 Sprachen, Ergebnis noch nicht geprüft).
- Regeln: jede Änderung auf 740×360 und Russisch prüfen – nichts scrollen, nichts abgeschnitten, nichts überlappt (Nutzer hasst das). Neue Texte in alle 10 Sprachen (i18n_texte.js + i18n_<sprache>.js, Sprüche in i18n_spr.js). Icons: englischen Prompt geben, Nutzer macht sie mit Gemini.
