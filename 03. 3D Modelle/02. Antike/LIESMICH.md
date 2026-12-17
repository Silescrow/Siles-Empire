
## Figuren (Antike-Bewohner, 06.12.2026)

Spiel-Fassung je ca. 5.000 Dreiecke, 512er Textur. Das Spiel setzt das Skelett selbst ein (Auto-Rig) – dafür muss die Figur im T-Pose stehen.

| Spiel-Fassung | Pose | Eignung | Meshy-Original |
|---|---|---|---|
| `bauer.glb` | T-Pose | ✔ Antike-Bauer | Original/bauer_original.glb |
| `aegypterin.glb` | A-Pose (Arme schräg) | ✔ geht mit Auto-Rig | Original/aegypterin_original.glb |
| `dorfbewohner.glb` | A-Pose (Arme schräg) | ✔ geht mit Auto-Rig | Original/dorfbewohner_original.glb |
| `roemerin.glb` | T-Pose (Priestess Of The Sand, 07.12.) | ✔ geht mit Auto-Rig | Original/roemerin_original.glb |
| `griechin.glb` | Arme leicht abgespreizt (Athena, 07.12.) | ? im Spiel testen | Original/griechin_original.glb |
| `baeuerin.glb` | A-Pose (Female Commoner) | ✔ im Spiel | Original/baeuerin_original.glb |
| `wuestenwanderer.glb` | T-Pose (Desert Sentinel, 06.12.) | ✔ geht mit Auto-Rig | Original/wuestenwanderer_original.glb |

## Gebäude (06.12.2026, verkleinert für das Spiel)

| Spiel-Gebäude | Datei | Meshy-Original |
|---|---|---|
| Stadtzentrum | Gebaeude/stadtzentrum_bastion.glb | Bastion Courtyard (07.12.) |
| Wohnhaus | Gebaeude/wohnhaus_lehm.glb (+ wohnhaus_lehm2.glb) | Small square mudbrick house / modular section |
| Kaserne | Gebaeude/kaserne_steinhaus.glb | Desert Stone House |
| Wachturm | Gebaeude/wachturm_roemisch.glb | roman military watchtower |
| Tempel | Gebaeude/tempel_griechisch.glb | hephaestus temple facade |
| Holzfällerhütte | Gebaeude/holzfaellerhuette.glb | MMORPG Tribal Wars wood |
| Steinmetz | Gebaeude/steinmetz_steinwand.glb | Hellfire Cave Tunnel Segment (07.12.) |
| Goldmine | Gebaeude/goldmine.glb | Lantern Mine Entrance |
| Jägerhütte | Gebaeude/jaegerhuette.glb | Whispering Cottage In The Meadow |
| Fischerhütte | Gebaeude/fischerhuette_stelzen.glb | Harbor Lantern Cottage |

Nicht verwendet: Great Hut (Steinzeit-Stil), Lantern Gate to the Stone Mine (zu dunkel), Ruine mit Schießscharte (Mauer, schon vorhanden), Desert Wanderer (Arme hängend).

| Marktplatz | Gebaeude/marktplatz_gewuerzstand.glb (+ marktstand_streifen, marktstand_ernte, marktstand_rund) | Spice Bazaar Stall, Striped Canopy, Rustic Harvest Stall, Harvest Haven |
| Försterhaus | Gebaeude/foersterhaus_bambus.glb | realist bamboo house |
| Goldsucherhütte | Gebaeude/goldsucherhuette_minentor.glb | Lantern Gate to the Stone Mine (im Spiel aufhellen) |

Alle Antike-Gebäude und Figuren sind jetzt da (07.12.2026).

## Neue Modelle aus TRELLIS (17.12.2026)

Quelle ab jetzt: **TRELLIS** (kostenlos, Bild → 3D) – https://huggingface.co/spaces/trellis-community/TRELLIS
Ablauf: Bild mit Gemini (weißer Hintergrund, 3/4-Ansicht, Figuren in T-Pose, **kein Wasser, kein Feuer** – kann TRELLIS nicht) → TRELLIS → GLB. Kostenloses Kontingent ca. 2 Modelle/Tag je Hugging-Face-Konto.
Vorlage-Bilder liegen in `Vorlagen Bilder/`.

| Original | Spiel | Dreiecke | Hinweis |
|---|---|---|---|
| Gebäude/Original/rathaus forum original.glb | Rathaus | 39.700 | gut |
| Gebäude/Original/bibliothek original.glb | Bibliothek (Forschung Antike) | 47.000 | gut |
| Figuren/Original/feldherr original.glb | Feldherr (Held) | 15.500 | T-Pose, Auto-Skelett ok |
| Figuren/Original/junge original.glb | Kind Junge | 8.200 | heller Fleck hinten am rechten Knie |
| Figuren/Original/maedchen original.glb | Kind Mädchen | 11.000 | gut |
| Deko/Original/feuerschale bronze original.glb | Feuerschale (Licht) | 18.900 | Flammen sind feste Zacken → abschneiden, echtes Feuer im Spiel |
| Gebäude/Original/hafen original.glb | Hafen | 21.000 | gut |
| Gebäude/Original/arena original.glb | Arena (allgemein) | 19.600 | gut |
| Schiffe/Original/transportschiff alt original.glb | Transportschiff (vorläufig) | 19.200 | Ruder nur auf einer Seite → neu mit „transportschiff neu“-Bild |

Noch offen: Transportschiff neu, Handelsschiff (beide von schräg oben, ohne Seile).
Getreidefeld: **kein Modell** (mehrere Felder sähen zugebaut aus) – wird im Spiel selbst gebaut (Textur + Halme, 4 Wachstumsstufen).
