# Termin 3: Git, Docker und Start Media-Lab (Sa, 12. Dezember, 10 Lektionen)

## Ziele des Tages

Am Ende des Tages haben alle Teilnehmenden:

1. ein eigenes Git-Repository, in dem jeder Arbeitsschritt ein Commit ist, und es auf GitHub hochgeladen.
2. mit `git status`, `git diff`, `git log` und `git restore` gearbeitet und erlebt, dass Git ein Sicherheitsnetz ist.
3. erklärt, was Image, Container, Port und Volume sind, und eigene Container gestartet.
4. das **Media-Lab** laufen: Jellyfin in Docker mit vier Testfilmen.
5. ein Python-Programm in Module aufgeteilt und mit Sets und einer neuen Dataclass so erweitert, dass es vorhersagt, welcher Client welchen Film umwandeln lassen muss.
6. die Vorhersage mit dem echten Jellyfin überprüft und den Code angepasst.
7. den eigenen Code mit einem Dockerfile in einen Container gepackt.

## Die Idee des Tages

Am Mittwoch haben wir vorhergesagt, welche Filme der Server umwandeln muss. Heute bauen wir den Server dazu und prüfen, ob die Vorhersage stimmt. Das ist die Leitfrage des Kurses im Kleinen: **Code liefert eine plausible Antwort. Stimmt sie auch?**

Der Tag wechselt zwischen Einrichten und Programmieren ab:

| Lektion | Art | Inhalt |
|---|---|---|
| 1 | Code lesen | Ankommen, Aufwärmen (KI-frei), Ziel des Tages live zeigen |
| 2 | Einrichten | Git: Repository anlegen, erste Commits |
| 3 | Programmieren | Aus einem Skript werden Module, jeder Schritt ein Commit |
| 4 | Einrichten und Programmieren | GitHub, dann Gründe statt `True`/`False` |
| 5 | Einrichten | Docker: Image, Container, Port, Volume. Jellyfin-Download starten |
| | | *Mittagspause* |
| 6 | Programmieren | Client-Profile mit Sets, dann bauen mit KI |
| 7 | Einrichten | Media-Lab: Jellyfin mit `docker compose` |
| 8 | Prüfen | Vorhersage gegen echtes Jellyfin, Code anpassen |
| 9 | Programmieren und Einrichten | Eigener Code im Container: Dockerfile |
| 10 | Review | Walkthroughs, Abschluss, Ausblick |

Pausen nach eurer Regelung. Gut passen eine kurze Pause nach Lektion 2, die Mittagspause nach Lektion 5 (der Jellyfin-Download läuft dann weiter) und eine Pause nach Lektion 8.

## Das Media-Lab

Ein Ordner, der ab heute bis zur Projektarbeit mitwächst:

```
media-lab/
├── README.md
├── .gitignore         media/ und __pycache__/ kommen nicht ins Repository
├── compose.yaml       Jellyfin 12.4 in Docker
├── health_report.py   Gesundheitsbericht, Stand vom Mittwoch, angepasst auf die Testfilme
└── media/movies/      vier Testfilme à 20 Sekunden, 14 MB
```

Die vier Testfilme sind synthetisch (Testbild und Sinuston), also ohne Urheberrecht, und decken je einen Fall ab:

| Film | Fall |
|---|---|
| Direct Play H264 AAC (2026).mp4 | spielt überall direkt |
| HEVC 10bit AC3 Surround (2026).mkv | Video-Codec und Farbtiefe, Surround-Ton |
| H264 DTS Audio (2026).mkv | Audio-Codec |
| H264 ASS Subtitles (2026).mkv | ASS-Untertitel, gelb (sieht man, ob eingebrannt wird) |

Am Stand vom Mittwoch fehlt die ASS-Regel: Der Startcode meldet den vierten Film als `False`. Das fällt in Lektion 4 auf.

**Stand am Ende des Tages** (Ordner `loesung/`): `models.py` (Dataclasses), `catalogue.py` (Daten der Filme und Client-Profile), `health_report.py` (Regeln und Ausgabe), `Dockerfile`, `compose.yaml` mit dem Bericht als zweitem Dienst. Getestet mit Python 3.13, Docker 29 und Jellyfin 12.4.

Nicht vorwegnehmen: Dateien lesen, JSON und `ffprobe` kommen am 19. Dezember (dann ersetzt `ffprobe` die Liste in `catalogue.py`), die Jellyfin-API kommt am 9. Januar (Web: Consume).

## Vorbereitung

### Mail an die Klasse, bis spätestens Donnerstag

Docker Desktop und die Downloads dauern zu lange für den Unterricht (Jellyfin allein: 750 MB, bei 25 Personen 19 GB über das WLAN). Vorschlag:

> Für Samstag bitte zu Hause vorbereiten (ca. 30 Minuten, das meiste ist Warten):
>
> 1. **Git** installieren: Windows: https://git-scm.com (alle Vorgaben übernehmen). macOS: im Terminal `git --version` eingeben und die angebotenen Entwicklerwerkzeuge installieren.
> 2. **GitHub-Konto** anlegen auf https://github.com (falls noch keines).
> 3. **Docker Desktop** installieren: https://www.docker.com/products/docker-desktop. Windows fragt eventuell nach WSL und einem Neustart, das ist normal.
> 4. Docker Desktop starten, dann im Terminal:
>    `docker pull jellyfin/jellyfin:12.4`
>    `docker pull python:3.13-slim`
>
> Wer auf dem Firmenlaptop keine Admin-Rechte hat oder bei dem Docker nicht startet: kein Problem, bitte kurz melden, wir arbeiten dann zu zweit.

### Für dich

- [ ] `media-lab.zip` (Startstand mit Testfilmen) am Ablageort, dazu `01_aufwaermen.py`.
- [ ] Media-Lab bei dir einmal komplett durchspielen, inklusive Jellyfin-Einrichtung.
- [ ] **Die Tabelle für Lektion 8 selbst ausfüllen:** Alle vier Filme in Chrome (oder deinem Browser) abspielen und die Wiedergabemethode notieren. Das Ergebnis hängt von Browser und Laptop ab (siehe Lektion 8), du solltest deines kennen.
- [ ] `jellyfin/jellyfin:12.4` und `python:3.13-slim` auf einem USB-Stick als Datei (`docker save -o jellyfin.tar jellyfin/jellyfin:12.4`) für alle, die die Mail verpasst haben. Laden mit `docker load -i jellyfin.tar`.
- [ ] Ein leeres Repository auf deinem GitHub-Konto bereit, um das Hochladen vorzuzeigen.
- [ ] Testfilme neu erzeugen geht mit `generate_test_media.py` (braucht ffmpeg). Nur nötig, wenn du etwas ändern willst.

## Ablauf

### Lektion 1: Ankommen und Aufwärmen

| Zeit | Was | Wie |
|---|---|---|
| 0–10 | Ankommen | Kurzer Rückblick Mittwoch. Kontrolle der Hausvorbereitung, Hände hoch: Git? Docker läuft? Jellyfin geladen? Wer nicht, bekommt jetzt den USB-Stick oder eine Partnerin. |
| 10–30 | Aufwärmen (KI-frei) | `01_aufwaermen.py`: zu zweit auf Papier vorhersagen, dann ausführen. Neu sind Sets (`{...}`, `&`, `-`, `in`), die brauchen wir in Lektion 6. Die letzte Zeile (`8`) leitet über: Variablen zeigen auf Objekte, sie kopieren sie nicht. |
| 30–45 | Ziel des Tages | Am Beamer dein fertiges Lab: Jellyfin mit den vier Filmen, den HEVC-Film abspielen und die Wiedergabeinfo zeigen («Transkodierung»), daneben den Gesundheitsbericht. «Heute Abend habt ihr das auf eurem Laptop, mit eurem Code, auf GitHub.» Danach `media-lab.zip` herunterladen und entpacken. |

### Lektion 2: Git einrichten, erste Commits

| Zeit | Was | Wie |
|---|---|---|
| 0–10 | Input | Warum Git: Sicherheitsnetz, Gedächtnis, Teamarbeit. Drei Orte an die Wandtafel: **Arbeitsordner → Staging → Repository**. |
| 10–20 | Einrichten | `git --version`, dann `git config --global user.name`, `user.email`, `init.defaultBranch main`. |
| 20–40 | Hands-on | Im Ordner `media-lab`: `git init`, `git status` (warum fehlt `media/`? → `.gitignore` lesen), `git add`, `git commit -m "Startstand Media-Lab"`. Dann eine kleine Änderung in `README.md`, `git diff`, Commit. `git log --oneline`. Danach dasselbe in VS Code in der Ansicht «Source Control» zeigen. |
| 40–45 | Regel | An die Wandtafel: **Läuft es? Dann Commit.** Eine Nachricht sagt, *was* sich geändert hat. |

### Lektion 3: Aus einem Skript werden Module

| Zeit | Was | Wie |
|---|---|---|
| 0–25 | Live-Coding, alle machen mit | `health_report.py` in drei Dateien aufteilen: `models.py` (Dataclasses), `catalogue.py` (die Liste `library`), `health_report.py` (Funktionen und Ausgabe). `import` und `from … import …` erklären. Nach jedem Schritt: ausführen, `git diff`, Commit. |
| 25–40 | Kaputtmachen erlaubt | Zu zweit: Eine Person löscht oder ändert etwas Beliebiges (eine Zeile in `models.py`, einen Import). Die andere findet mit `git status` und `git diff` heraus, was. Dann `git restore <datei>`. Zweite Runde: die KI eine Datei «verbessern» lassen, mit `git diff` jede Änderung prüfen und entscheiden: Commit oder `git restore`. |
| 40–45 | Kurz besprechen | Was hat die KI geändert, das niemand bestellt hat? |

### Lektion 4: GitHub, dann Gründe statt True/False

| Zeit | Was | Wie |
|---|---|---|
| 0–20 | GitHub | In VS Code: «Publish Branch», mit GitHub anmelden, privates Repository `media-lab`. Auf github.com: Commits anschauen, `media/` fehlt (gut so). Eine Zeile in `README.md` direkt auf GitHub ändern, dann lokal `git pull` (bzw. «Sync»). Begriffe: **lokal und remote, push und pull**. |
| 20–40 | Programmieren | Frage an die Klasse: «Der Bericht sagt `True`. Warum muss umgewandelt werden?» Gemeinsam `needs_transcoding` zu `transcoding_reasons` umbauen, Rückgabe `list[str]`. Dabei fällt der ASS-Film auf (Startcode: `False`) und bekommt seine Regel. |
| 40–45 | Commit und push | Erster echter Arbeitszyklus: ändern, ausführen, Commit, push. |

### Lektion 5: Docker

| Zeit | Was | Wie |
|---|---|---|
| 0–10 | Input | Problem «bei mir läuft es». Begriffe an die Wandtafel: **Image** (Bauplan, unveränderlich), **Container** (laufende Instanz), **Port** (Tür nach aussen), **Volume** (Ordner, der den Container überlebt). |
| 10–35 | Hands-on | Schritt für Schritt: `docker run hello-world`; `docker run -it --rm python:3.13-slim python` (Python ohne Installation, Version prüfen, `exit()`); im Ordner `media-lab` ein kleiner Webserver mit Port und Volume: `docker run -d --rm --name web -p 8080:8000 -v ./media:/srv:ro python:3.13-slim python -m http.server -d /srv`, im Browser `localhost:8080` zeigt die Testfilme. Dann `docker ps`, `docker logs web`, `docker stop web`. Dazwischen in Docker Desktop zuschauen. Braucht kein weiteres Image. |
| 35–45 | Vor der Mittagspause | Wer Jellyfin noch nicht hat: jetzt `docker pull jellyfin/jellyfin:12.4` (oder `docker load` vom USB-Stick). Lädt über Mittag. |

### Lektion 6: Client-Profile mit Sets, dann bauen mit KI

| Zeit | Was | Wie |
|---|---|---|
| 0–20 | Live-Coding | Frage: «Ein alter Fernseher und ein Browser können verschiedene Codecs. Wie bilden wir das ab, ohne für jedes Gerät neue `if` zu schreiben?» Neue Dataclass `ClientProfile` mit `set[str]` für Video, Audio, Untertitel und `maximum_bit_depth`. `transcoding_reasons(media_file, client)` prüft mit `not in`. Liste `clients` in `catalogue.py`. **Regeln werden zu Daten.** Commit. |
| 20–25 | Spezifizieren (auf Papier) | Auftrag: eine Übersicht, die zeigt, welcher Client welchen Film direkt abspielt. Wie soll sie aussehen? Was steht in den Zellen? |
| 25–40 | Bauen mit KI | Erst dann die KI bauen lassen. **Regel wie immer:** Nur übernehmen, was man erklären kann. Wer fertig ist: ein drittes Profil (z. B. das eigene Handy) recherchieren und eintragen. |
| 40–45 | Commit und push | Zwei Personen zeigen ihre Übersicht. |

### Lektion 7: Das Media-Lab mit Docker Compose

| Zeit | Was | Wie |
|---|---|---|
| 0–10 | `compose.yaml` lesen | Gemeinsam Zeile für Zeile: Dienst, Image mit fester Version (warum nicht `latest`?), Port, die drei Volumes. Warum `:ro` bei `media`? |
| 10–30 | Hands-on | `docker compose up -d`, `docker compose ps`, `localhost:8096`. Einrichtungsassistent: Sprache, Benutzer, Mediathek «Filme» mit Ordner `/media/movies` (der Pfad **im** Container!). Warten, bis die vier Filme erscheinen. |
| 30–40 | Verstehen | `docker compose down`, dann wieder `up -d`: Der Benutzer ist noch da. Warum? (Volume.) Was wäre ohne? |
| 40–45 | Commit | Nichts geändert? `git status` zeigt es. Gut: Die ganze Server-Einrichtung steckt in `compose.yaml`, die schon im Repository ist. |

### Lektion 8: Stimmt die Vorhersage?

| Zeit | Was | Wie |
|---|---|---|
| 0–25 | Messen | Zu zweit alle vier Filme in Jellyfin abspielen. Im Player unter Einstellungen die **Wiedergabeinfo** öffnen und die Wiedergabemethode notieren (Direkte Wiedergabe, Direct Stream, Transkodierung, mit Grund). Parallel im Terminal `docker stats`: Beim Transkodieren springt die CPU hoch. Tabelle an die Wandtafel: Film, unser Bericht, Jellyfin, Browser. |
| 25–40 | Code anpassen | Das Profil «Browser» in `catalogue.py` so ändern, dass der Bericht mit dem übereinstimmt, was Jellyfin im eigenen Browser tut. Commit und push. |
| 40–45 | Besprechen | Warum haben nicht alle dieselbe Tabelle? Der Client entscheidet, nicht der Film. Deshalb sind die Regeln Daten und nicht `if`. |

Was in der Regel herauskommt (Chrome, ohne Gewähr, darum selbst vorher prüfen): H264/AAC spielt direkt. DTS wird immer umgewandelt (Ton). AC3 kann Chrome nicht, HEVC 10 Bit hängt von der Hardware ab. Der ASS-Film spielt im Browser meist **direkt**, weil der Jellyfin-Webclient ASS selbst zeichnet. Unser «Alter Fernseher» würde ihn einbrennen lassen. Genau diese Unterschiede sind der Lernanlass.

### Lektion 9: Eigener Code im Container

| Zeit | Was | Wie |
|---|---|---|
| 0–15 | Dockerfile | Gemeinsam vier Zeilen schreiben: `FROM`, `WORKDIR`, `COPY`, `CMD`. `docker build -t health-report .` und `docker run --rm health-report`. |
| 15–30 | Ins Lab einbauen | Zweiter Dienst `health-report` mit `build: .` in `compose.yaml`. Ausführen mit `docker compose run --rm health-report`. Commit und push: Jetzt beschreibt das Repository das ganze Lab. |
| 30–45 | KI-Vergleich | Die KI dasselbe Dockerfile schreiben lassen und zu zweit Zeile für Zeile vergleichen. Typisch: `python:latest` (keine feste Version), `pip install -r requirements.txt` ohne Datei, `COPY . .` (kopiert auch `media/`). Was davon ist falsch, was nur unnötig? |

### Lektion 10: Review und Abschluss

| Zeit | Was | Wie |
|---|---|---|
| 0–25 | Walkthroughs | Drei bis vier Personen erklären am Beamer (je fünf Minuten): ihre Übersicht aus Lektion 6, ihr Browser-Profil und ihren `git log`. Fragen dazu: «Was passiert, wenn ein Film gar keine Audiospur hat?» «Welcher Commit hat die ASS-Regel gebracht?» |
| 25–35 | Aufräumen | Alle: letzter Commit, push, auf GitHub kontrollieren. `docker compose down`. |
| 35–45 | Abschluss | Was haben wir heute gemacht? Ausblick auf 19. Dezember: Statt die Filme in `catalogue.py` abzutippen, liest das Programm sie mit `ffprobe` aus `media/`. Keine Pflichtaufgabe. |

## Reserve, falls es schneller geht

- **Branches** (passt nach Lektion 6 oder 9): `git switch -c drittes-profil`, Profil eintragen, Commit, zurück auf `main`, `git merge`. Vorbereitung auf Teamarbeit.
- **Eigene Medien** (Lektion 8): Wer Big Buck Bunny hat, legt ihn nach `media/movies/Big Buck Bunny (2008)/` und trägt ihn in `catalogue.py` ein. Stimmt die Vorhersage auch für einen echten Film?
- **`docker compose logs -f jellyfin`** während eines Films lesen: Man sieht den ffmpeg-Aufruf, mit dem Jellyfin transkodiert.
- **Zwei Jellyfin-Instanzen** (für die Schnellen in Lektion 7): `compose.yaml` kopieren und mit einem anderen Port und anderen Volumes starten. Was muss sich ändern, was darf gleich bleiben?

## Typische Stolpersteine

| Problem | Lösung |
|---|---|
| macOS: `git` startet die Installation der Entwicklerwerkzeuge | Durchlaufen lassen (5 bis 15 Minuten), in der Zwischenzeit mit der Nachbarin arbeiten. |
| `git commit` öffnet einen Editor (vim) | `-m "Nachricht"` vergessen. Mit `Esc`, `:q!`, Enter verlassen. Oder dauerhaft: `git config --global core.editor "code --wait"`. |
| `Author identity unknown` | `user.name` und `user.email` aus Lektion 2 fehlen. |
| Publish auf GitHub fragt nach Passwort | Nicht das GitHub-Passwort eingeben, sondern im Browser-Fenster anmelden, das VS Code öffnet. |
| `docker: command not found` oder `Cannot connect to the Docker daemon` | Docker Desktop ist nicht gestartet. Starten, warten, bis das Wal-Symbol ruhig ist. |
| Windows: Docker verlangt WSL | Im Terminal als Admin `wsl --install`, Neustart. Ohne Admin-Rechte: zu zweit arbeiten. |
| Port 8096 oder 8080 ist belegt | Linke Zahl ändern, z. B. `"8097:8096"`, dann `localhost:8097`. |
| Jellyfin zeigt keine Filme | Ordner in Jellyfin muss `/media/movies` sein, nicht der Pfad auf dem Laptop. `docker compose` im Ordner `media-lab` ausführen, sonst stimmt `./media` nicht. |
| `ModuleNotFoundError: No module named 'models'` | Skript aus einem anderen Ordner gestartet. In VS Code den Ordner `media-lab` öffnen, nicht den Kursordner darüber. |
| Firmen-VPN oder Proxy blockiert Docker Hub | Images vom USB-Stick laden (`docker load -i …`). |

## Material

- [regieplan.md](regieplan.md): detaillierter Ablauf Minute für Minute, mit Befehlen, Code, Fragen und Lösungen
- [01_aufwaermen.py](01_aufwaermen.py): Vorhersagen mit Dataclasses und Sets (Lektion 1)
- [media-lab.zip](media-lab.zip): Startstand für die Teilnehmenden, mit Testfilmen
- [media-lab/](media-lab/): derselbe Startstand, entpackt
- [loesung/](loesung/): Stand am Ende des Tages (ohne Testfilme)
- [generate_test_media.py](generate_test_media.py): erzeugt die Testfilme neu, nur für dich
