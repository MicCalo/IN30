# Regieplan Termin 3 (Sa, 12. Dezember)

Dein Spickzettel für den Tag, Minute für Minute. Ergänzt den [Ablaufplan](ablaufplan.md): Dort stehen Ziele und Begründungen, hier steht, was du tippst, fragst und sagst.

Legende: **Sagen** = Kernsatz für die Klasse, **Fragen** = an die Zweiergruppen, 30 Sekunden Zeit, dann eine Gruppe antworten lassen, **Tippen** = am Beamer, alle machen mit.

Befehle für Windows (PowerShell) und macOS sind gleich, ausser `python` (Windows) gegen `python3` (macOS).

## Vor dem Unterricht (20 Minuten)

- [ ] `media-lab.zip` und `01_aufwaermen.py` am Ablageort, Link an der Wandtafel
- [ ] USB-Stick mit `jellyfin.tar` und `python.tar` (`docker save`) bereit
- [ ] Docker Desktop läuft, dein Lab ist eingerichtet und gestartet (für die Demo in Lektion 1)
- [ ] Deine Tabelle aus der Vorbereitung für Lektion 8 griffbereit
- [ ] Zweiter, leerer Ordner `media-lab` aus dem Zip für das Mitmachen am Beamer (nicht dein fertiges Lab)
- [ ] VS Code: Schrift gross, Terminal unten sichtbar
- [ ] Wandtafel: links Platz für die Git-Grafik (bleibt den ganzen Tag), rechts für die Docker-Begriffe

## Lektion 1: Ankommen und Aufwärmen

### 0–10 Ankommen

1. **Sagen:** «Am Mittwoch haben wir vorhergesagt, welche Filme der Server umwandeln muss. Heute bauen wir den Server dazu und prüfen, ob wir recht hatten.»
2. **Fragen** (Hände hoch): «Wer hat Git installiert? Docker Desktop läuft? Jellyfin geladen?»
3. Wer nichts hat: USB-Stick weitergeben, Installation jetzt starten, für Lektion 1 und 2 neben jemanden setzen.

### 10–30 Aufwärmen mit `01_aufwaermen.py` (KI-frei)

1. Datei zeigen, **nicht ausführen**. Zu zweit auf Papier alle Ausgaben vorhersagen (10 Minuten).
2. Ausführen und vergleichen:

| Zeile | Ausgabe | Was besprechen |
|---|---|---|
| `video.codec_name, audio.bit_depth` | `hevc 0` | Vorgabewert `0` greift |
| `audio == Stream("audio", "ac3")` | `True` | Dataclasses vergleichen Inhalte, nicht Identität |
| `len(streams), streams[-1].codec_name` | `3 aac` | `-1` ist das letzte Element |
| List Comprehension | `['ac3', 'aac']` | Wie am Mittwoch |
| `len(television_audio)` | `2` | **Ein Set hat jedes Element nur einmal** |
| `"dts" in television_audio` | `False` | `in` geht bei Sets sehr schnell |
| `&` | `{'aac'}` | Schnittmenge: was beide können |
| `-` | `{'ac3'}` | Differenz: was nur der Fernseher kann |
| `streams[0].bit_depth` | `8` | Siehe unten |

3. Letzte Zeile: **Fragen:** «Warum `8`? Wir haben doch `video` geändert, nicht `streams[0]`.» **Erwartet:** Beide Namen zeigen auf dasselbe Objekt. **Sagen:** «Eine Liste speichert keine Kopien, sondern Verweise.»
4. **Sagen:** «Sets brauchen wir nach dem Mittag. Merkt euch: keine Duplikate, `in`, `&`, `-`.»

### 30–45 Ziel des Tages

1. Dein Jellyfin am Beamer (`localhost:8096`): die vier Filme.
2. «HEVC 10bit AC3 Surround» abspielen, im Player Zahnrad, **Wiedergabeinfo**: «Transkodierung» mit Grund.
3. Daneben im Terminal deinen fertigen Bericht: `python health_report.py`.
4. **Sagen:** «Das habt ihr heute Abend auf eurem Laptop. Mit eurem Code, jeder Schritt gespeichert, auf GitHub.»
5. Alle laden `media-lab.zip`, entpacken an einen festen Ort (z. B. `Dokumente/kurs/media-lab`), öffnen den Ordner `media-lab` in VS Code (**genau diesen Ordner**, nicht den darüber) und führen `health_report.py` aus.

**Erwartet:**

```
Direct Play H264 AAC (2026).mp4 False
HEVC 10bit AC3 Surround (2026).mkv True
H264 DTS Audio (2026).mkv True
H264 ASS Subtitles (2026).mkv False
```

Noch nicht auf das `False` beim ASS-Film eingehen. Wer es bemerkt: «Gut gesehen, merk es dir bis Lektion 4.»

## Lektion 2: Git einrichten, erste Commits

### 0–10 Input

**Fragen:** «Wer hat schon einmal eine Datei `bericht_final_v2_wirklich_final.docx` gehabt?» Lachen abholen.

**Sagen:** «Git merkt sich jeden Stand eures Projekts. Ihr könnt jederzeit zurück, seht, was sich geändert hat, und arbeitet später im Team am selben Code. Und ganz wichtig mit KI: Wenn die KI etwas kaputt macht, holt ihr den letzten guten Stand zurück.»

An die Wandtafel (bleibt den ganzen Tag):

```
Arbeitsordner  --git add-->  Staging  --git commit-->  Repository  --git push-->  GitHub
   (Dateien)                (bereit)                   (lokal)                   (remote)
```

**Sagen:** «Staging ist der Einkaufskorb: Ihr legt hinein, was in den nächsten Commit soll. Der Commit ist das Foto.»

### 10–20 Einrichten

**Tippen** (im Terminal von VS Code):

```
git --version
git config --global user.name "Vorname Nachname"
git config --global user.email "name@example.com"
git config --global init.defaultBranch main
```

**Sagen:** «Die E-Mail steht in jedem Commit. Nehmt die, mit der ihr bei GitHub angemeldet seid.»

### 20–40 Hands-on

**Tippen**, Schritt für Schritt, nach jedem Befehl kurz warten, bis alle so weit sind:

```
git init
git status
```

**Fragen:** «`git status` listet `README.md`, `compose.yaml` usw. Was fehlt?» **Erwartet:** `media/`. **Fragen:** «Warum?» `.gitignore` gemeinsam öffnen und lesen. **Sagen:** «Videos gehören nicht ins Repository: gross, binär, und in einer echten Mediathek urheberrechtlich geschützt.»

```
git add .
git status
git commit -m "Startstand Media-Lab"
git log
```

Dann eine Änderung: In `README.md` unter dem Titel eine Zeile ergänzen, z. B. `Gebaut von Vorname am 12. Dezember.`

```
git status
git diff
git add README.md
git commit -m "Autor im README"
git log --oneline
```

**Fragen:** «Was zeigt `git diff`, was `git status`?» **Erwartet:** `status` *welche* Dateien, `diff` *was genau* (grün neu, rot weg).

Zum Schluss dasselbe in VS Code zeigen: Seitenleiste «Source Control» (Ctrl+Shift+G). Datei anklicken zeigt den Diff, «+» ist `git add`, Nachricht eingeben und «Commit» ist `git commit`. **Sagen:** «Beides ist dasselbe. Ich zeige das Terminal, damit ihr wisst, was die Knöpfe tun.»

### 40–45 Regel

An die Wandtafel: **«Läuft es? Dann Commit.»** Gute Nachricht: sagt, *was* sich geändert hat, z. B. «ASS-Regel ergänzt». Schlecht: «Änderungen», «asdf», «fix».

## Lektion 3: Aus einem Skript werden Module

### 0–25 Live-Coding

**Fragen:** «`health_report.py` hat Datentypen, Daten und Logik in einer Datei. Am 19. Dezember wollen wir die Daten aus den Filmen lesen statt abtippen. Was müssten wir dann ändern?» **Erwartet:** nur die Liste. **Sagen:** «Dann soll die Liste in einer eigenen Datei stehen. Das nennt man Modul.»

**Schritt 1:** Neue Datei `models.py`, die beiden Dataclasses aus `health_report.py` **ausschneiden** und einfügen:

```python
from dataclasses import dataclass


@dataclass
class Stream:
    codec_type: str  # "video", "audio" oder "subtitle"
    codec_name: str
    language: str | None = None
    channels: int = 0
    bit_depth: int = 0


@dataclass
class MediaFile:
    file_name: str
    duration_seconds: int
    streams: list[Stream]
```

In `health_report.py` oben `from dataclasses import dataclass` ersetzen durch:

```python
from models import MediaFile, Stream
```

Ausführen. Läuft? `git status` (eine neue, eine geänderte Datei), `git diff`, Commit «Dataclasses in models.py».

**Schritt 2:** Neue Datei `catalogue.py`, die Liste `library` ausschneiden und einfügen, oben:

```python
# Die Daten des Media-Labs. Am 19. Dezember ersetzen wir library durch ffprobe.
from models import MediaFile, Stream
```

In `health_report.py` oben:

```python
from catalogue import library
from models import MediaFile
```

Ausführen. VS Code zeigt `Stream` vielleicht grau (nicht mehr gebraucht) in `health_report.py`: genau, nur noch `MediaFile` importieren. Commit «Filme in catalogue.py».

**Fragen:** «Was passiert genau bei `from catalogue import library`?» **Erwartet:** Python führt `catalogue.py` einmal aus und holt sich daraus den Namen `library`.

### 25–40 Kaputtmachen erlaubt

**Runde 1 (10 Minuten):** Zu zweit. Eine Person dreht sich weg, die andere ändert etwas Kleines in irgendeiner Datei (z. B. `bit_depth` in `bitdepth` umbenennen, einen Import löschen, eine Zahl ändern) und speichert. Die erste Person findet mit `git status` und `git diff` heraus, was passiert ist, und holt den Stand zurück:

```
git restore models.py
```

Dann tauschen.

**Runde 2 (5 Minuten):** Die KI bitten: «Verbessere diese Datei» (`health_report.py` hineinkopieren), das Ergebnis einfügen und speichern. Mit `git diff` jede Änderung anschauen. Entscheiden: übernehmen (Commit) oder `git restore`.

### 40–45 Besprechen

**Fragen:** «Was hat die KI geändert, das niemand bestellt hat?» Typisch: Docstrings, `if __name__ == "__main__":`, umbenannte Variablen, `Optional[str]` statt `str | None`, Logging. **Sagen:** «Ohne `git diff` hättet ihr das nicht gesehen. Mit Git ist jede KI-Änderung ein Vorschlag, den ihr annehmt oder ablehnt.»

*Kurze Pause.*

## Lektion 4: GitHub, dann Gründe statt True/False

### 0–20 GitHub

1. In VS Code, Source Control: Knopf **«Publish Branch»**.
2. VS Code fragt nach der GitHub-Anmeldung: im Browser anmelden, zurück zu VS Code.
3. **«Publish to GitHub private repository»** wählen, Name `media-lab`.
4. VS Code bietet «Open on GitHub» an. Dort zeigen: Dateien, Commits (Uhr-Symbol), Klick auf einen Commit zeigt den Diff. **Fragen:** «Was fehlt?» **Erwartet:** `media/`, wegen `.gitignore`.
5. Auf GitHub `README.md` öffnen, Stift, eine Zeile ergänzen (z. B. `Läuft mit Docker.`), «Commit changes».
6. Zurück in VS Code: **Tippen** `git pull` (oder «Sync Changes»). Die Zeile ist lokal da.

**Sagen** (an die Git-Grafik der Wandtafel): «`push` schickt eure Commits zu GitHub, `pull` holt Commits von dort. GitHub ist die Kopie, die nicht mit eurem Laptop verloren geht.»

Wer ohne VS Code arbeiten will: leeres privates Repository auf github.com anlegen, dann die drei Befehle, die GitHub anzeigt (`git remote add origin …`, `git push -u origin main`).

### 20–40 Programmieren: Gründe statt True/False

**Fragen:** «Der Bericht sagt beim HEVC-Film `True`. Was macht ihr mit dieser Information?» **Erwartet:** wenig, man weiss nicht, *was* das Problem ist.

**Fragen:** «Und der ASS-Film? Am Mittwoch hatte unser Gesundheitsbericht ASS als Grund.» **Erwartet:** Regel fehlt, deshalb `False`.

**Tippen** in `health_report.py`, die Funktion `needs_transcoding` ersetzen (auch `streams_of_type` fällt weg):

```python
def transcoding_reasons(media_file: MediaFile) -> list[str]:
    reasons = []
    for stream in media_file.streams:
        if stream.codec_type == "video" and stream.codec_name != "h264":
            reasons.append(f"Video-Codec {stream.codec_name}")
        if stream.codec_type == "video" and stream.bit_depth > 8:
            reasons.append(f"Farbtiefe {stream.bit_depth} Bit")
        if stream.codec_type == "audio" and stream.codec_name in ("dts", "truehd"):
            reasons.append(f"Audio-Codec {stream.codec_name}")
        if stream.codec_type == "subtitle" and stream.codec_name == "ass":
            reasons.append("ASS-Untertitel einbrennen")
    return reasons


for media_file in library:
    reasons = transcoding_reasons(media_file)
    if reasons:
        print(f"UMWANDELN  {media_file.file_name}: {', '.join(reasons)}")
    else:
        print(f"OK         {media_file.file_name}")
```

**Erwartet:**

```
OK         Direct Play H264 AAC (2026).mp4
UMWANDELN  HEVC 10bit AC3 Surround (2026).mkv: Video-Codec hevc, Farbtiefe 10 Bit
UMWANDELN  H264 DTS Audio (2026).mkv: Audio-Codec dts
UMWANDELN  H264 ASS Subtitles (2026).mkv: ASS-Untertitel einbrennen
```

Besprechen:

- **Fragen:** «Warum geht `if reasons:`?» **Erwartet:** Eine leere Liste gilt als falsch.
- **Fragen:** «Was macht `', '.join(reasons)`?» Liste zu einem Text mit Komma dazwischen.
- **Fragen:** «Warum nicht `return` beim ersten Grund wie vorher?» Wir wollen *alle* Gründe. (Bogen zu Fehler 3 vom Mittwoch.)

### 40–45 Commit und push

```
git add .
git commit -m "Gründe statt True/False, ASS-Regel ergänzt"
git push
```

Auf GitHub nachschauen.

## Lektion 5: Docker

### 0–10 Input

**Fragen:** «Ihr gebt euer Programm jemandem, und es läuft nicht. Was kann alles anders sein?» **Erwartet:** Python-Version, fehlende Pakete, Betriebssystem, Pfade.

**Sagen:** «Docker packt ein Programm mit allem, was es braucht, in eine Kiste. Die Kiste läuft überall gleich.»

An die Wandtafel (rechts):

| Begriff | Bild | Beispiel heute |
|---|---|---|
| **Image** | Bauplan, unveränderlich | `python:3.13-slim`, `jellyfin/jellyfin:12.4` |
| **Container** | ein laufendes Exemplar des Bauplans | unser Jellyfin |
| **Port** | Tür von aussen in den Container | `8096:8096` (Laptop:Container) |
| **Volume** | Ordner, der den Container überlebt | Jellyfin-Einstellungen, unsere Filme |

### 10–35 Hands-on

**Tippen**, nach jedem Schritt in Docker Desktop zeigen, was erscheint.

**1. Hallo Docker**

```
docker run hello-world
```

Text gemeinsam lesen: Image heruntergeladen, Container gestartet, Text ausgegeben, beendet.

**2. Python ohne Installation**

```
docker run -it --rm python:3.13-slim python
```

Darin: `import sys` und `sys.version`, dann `exit()`. **Fragen:** «Welche Python-Version habt ihr auf dem Laptop? Welche im Container?» **Sagen:** «`--rm` räumt den Container nach dem Beenden weg, `-it` heisst: ich will tippen.»

**3. Webserver mit Port und Volume** (im Ordner `media-lab`):

```
docker run -d --rm --name web -p 8080:8000 -v ./media:/srv:ro python:3.13-slim python -m http.server -d /srv
```

Im Browser `localhost:8080`: die Testfilme. Den Befehl an der Wandtafel zerlegen:

| Teil | Bedeutung |
|---|---|
| `-d` | im Hintergrund |
| `--name web` | Name statt zufälliger Name |
| `-p 8080:8000` | Laptop-Port 8080 führt zu Port 8000 im Container |
| `-v ./media:/srv:ro` | Ordner `media` erscheint im Container als `/srv`, nur lesen |
| `python -m http.server -d /srv` | was im Container läuft |

```
docker ps
docker logs web
docker stop web
docker ps
```

**Fragen:** «Was passiert, wenn ich `-p 8080:8000` weglasse?» **Erwartet:** Der Server läuft, aber man kommt nicht hin. Wer will, probiert es aus.

### 35–45 Vor der Mittagspause

```
docker images
```

Wer `jellyfin/jellyfin` mit `12.4` nicht sieht: `docker pull jellyfin/jellyfin:12.4` oder vom USB-Stick `docker load -i jellyfin.tar`. **Sagen:** «Lasst den Laptop offen, das läuft über Mittag.»

*Mittagspause.*

## Lektion 6: Client-Profile mit Sets, dann bauen mit KI

### 0–20 Live-Coding

**Fragen:** «Unsere Regeln sagen: alles ausser H264 muss umgewandelt werden. Stimmt das für jeden Fernseher? Fürs Handy? Für den Browser?» **Erwartet:** Nein, jedes Gerät kann anderes.

**Fragen:** «Wie bauen wir das, ohne für jedes Gerät einen neuen Block `if` zu schreiben?» Antworten sammeln, dann: **Sagen:** «Wir beschreiben jedes Gerät mit Daten: welche Codecs es kann. Dafür haben wir heute Morgen Sets geübt.»

**Tippen** in `models.py`, unten:

```python
@dataclass
class ClientProfile:
    name: str
    video_codecs: set[str]
    audio_codecs: set[str]
    subtitle_codecs: set[str]
    maximum_bit_depth: int = 8
```

In `catalogue.py` den Import ergänzen (`from models import ClientProfile, MediaFile, Stream`) und unten:

```python
clients = [
    ClientProfile(
        name="Alter Fernseher",
        video_codecs={"h264"},
        audio_codecs={"aac", "ac3"},
        subtitle_codecs={"subrip"},
    ),
    ClientProfile(
        name="Browser",
        video_codecs={"h264", "hevc"},
        audio_codecs={"aac", "ac3"},
        subtitle_codecs={"subrip"},
    ),
]
```

Das Browser-Profil ist absichtlich geraten. In Lektion 8 prüfen wir es.

In `health_report.py` die Funktion umbauen. **Fragen** vor dem Tippen: «Was muss die Funktion jetzt zusätzlich wissen?» **Erwartet:** für welchen Client.

```python
from catalogue import clients, library
from models import ClientProfile, MediaFile


def transcoding_reasons(media_file: MediaFile, client: ClientProfile) -> list[str]:
    reasons = []
    for stream in media_file.streams:
        if stream.codec_type == "video":
            if stream.codec_name not in client.video_codecs:
                reasons.append(f"Video-Codec {stream.codec_name}")
            if stream.bit_depth > client.maximum_bit_depth:
                reasons.append(f"Farbtiefe {stream.bit_depth} Bit")
        elif stream.codec_type == "audio":
            if stream.codec_name not in client.audio_codecs:
                reasons.append(f"Audio-Codec {stream.codec_name}")
        elif stream.codec_type == "subtitle":
            if stream.codec_name not in client.subtitle_codecs:
                reasons.append(f"Untertitel {stream.codec_name} einbrennen")
    return reasons


def print_report(client: ClientProfile) -> None:
    print(f"Gesundheitsbericht für: {client.name}")
    for media_file in library:
        reasons = transcoding_reasons(media_file, client)
        if reasons:
            print(f"  UMWANDELN  {media_file.file_name}: {', '.join(reasons)}")
        else:
            print(f"  OK         {media_file.file_name}")
    print()


for client in clients:
    print_report(client)
```

**Erwartet** (mit dem geratenen Browser-Profil):

```
Gesundheitsbericht für: Alter Fernseher
  OK         Direct Play H264 AAC (2026).mp4
  UMWANDELN  HEVC 10bit AC3 Surround (2026).mkv: Video-Codec hevc, Farbtiefe 10 Bit
  UMWANDELN  H264 DTS Audio (2026).mkv: Audio-Codec dts
  UMWANDELN  H264 ASS Subtitles (2026).mkv: Untertitel ass einbrennen

Gesundheitsbericht für: Browser
  OK         Direct Play H264 AAC (2026).mp4
  UMWANDELN  HEVC 10bit AC3 Surround (2026).mkv: Farbtiefe 10 Bit
  UMWANDELN  H264 DTS Audio (2026).mkv: Audio-Codec dts
  UMWANDELN  H264 ASS Subtitles (2026).mkv: Untertitel ass einbrennen
```

**Fragen:** «Wir wollen einen dritten Client, z. B. das Handy. Was müssen wir am Code ändern?» **Erwartet:** nichts, nur ein Eintrag in `clients`. **Sagen** (an die Wandtafel): **«Regeln werden zu Daten.»** So macht es Jellyfin selbst, dort heisst das «Device Profile».

Commit «Client-Profile».

### 20–25 Spezifizieren (auf Papier)

Auftrag an der Wandtafel: **«Eine Übersicht: Welcher Client spielt welchen Film direkt ab?»** Zu zweit fünf Minuten auf Papier: Wie sieht die Ausgabe aus? Zeilen, Spalten, was steht in den Zellen? Was passiert bei einem langen Filmnamen?

### 25–40 Bauen mit KI

Erst jetzt die KI. Tipp: der KI `models.py`, `catalogue.py` und die eigene Skizze geben. **Regel wie immer:** Nur übernehmen, was man erklären kann. Wer fertig ist: ein drittes Profil recherchieren (z. B. das eigene Handy oder den Fernseher zu Hause) und eintragen.

Eine mögliche Lösung, falls jemand ganz feststeckt:

```python
def print_overview() -> None:
    print(f"{'Film':40}", end="")
    for client in clients:
        print(f"{client.name:18}", end="")
    print()
    for media_file in library:
        print(f"{media_file.file_name:40}", end="")
        for client in clients:
            result = "umwandeln" if transcoding_reasons(media_file, client) else "direkt"
            print(f"{result:18}", end="")
        print()
```

### 40–45 Zeigen, Commit und push

Zwei Personen zeigen ihre Übersicht am Beamer. **Fragen:** «Passt die Ausgabe zur Skizze auf eurem Papier?»

## Lektion 7: Das Media-Lab mit Docker Compose

### 0–10 `compose.yaml` lesen

Datei am Beamer, gemeinsam Zeile für Zeile:

```yaml
services:
  jellyfin:
    image: jellyfin/jellyfin:12.4
    ports:
      - "8096:8096"
    volumes:
      - jellyfin-config:/config
      - jellyfin-cache:/cache
      - ./media:/media:ro

volumes:
  jellyfin-config:
  jellyfin-cache:
```

- **Fragen:** «Wo habt ihr `8096:8096` und `./media:/media:ro` heute schon gesehen?» **Erwartet:** bei `docker run`, Lektion 5. **Sagen:** «`compose.yaml` ist der `docker run`-Befehl, aufgeschrieben. Und weil er in einer Datei steht, ist er im Git.»
- **Fragen:** «Warum `12.4` und nicht `latest`?» **Erwartet:** Damit alle dasselbe haben, auch in drei Monaten.
- **Fragen:** «Warum `:ro` bei den Filmen?» **Erwartet:** Jellyfin soll die Filme nicht verändern können.
- `jellyfin-config` ist ein **benanntes Volume**: Docker verwaltet den Ordner selbst. Darin speichert Jellyfin Benutzer und Einstellungen.

### 10–30 Hands-on

**Tippen** (im Ordner `media-lab`):

```
docker compose up -d
docker compose ps
```

Im Browser `localhost:8096`. Einrichtungsassistent gemeinsam:

1. Sprache: Deutsch.
2. Benutzer: eigener Name, Passwort (einfach, nur lokal).
3. Mediathek hinzufügen: Typ **Filme**, Ordner **`/media/movies`**. **Sagen:** «Das ist der Pfad *im* Container. Den Pfad auf eurem Laptop kennt Jellyfin nicht.» Sprache und Land: Deutsch, Schweiz. Rest Vorgabe.
4. Fernzugriff: Vorgabe lassen. Fertig, anmelden.

Nach ein paar Sekunden erscheinen die vier Filme (ohne Cover, es sind ja keine echten Filme). Wer keine Filme sieht: Stolpersteine im Ablaufplan.

### 30–40 Verstehen

```
docker compose down
docker compose ps
docker compose up -d
```

Im Browser neu laden. **Fragen:** «Der Container war weg. Warum ist euer Benutzer noch da?» **Erwartet:** Er liegt im Volume `jellyfin-config`, nicht im Container.

**Sagen:** «Container sind Wegwerfware. Was bleiben soll, gehört in ein Volume.»

Wer schnell ist: Reserve «Zwei Jellyfin-Instanzen» aus dem Ablaufplan.

### 40–45 Git

```
git status
```

**Fragen:** «Wir haben einen ganzen Server eingerichtet. Warum meldet Git nichts?» **Erwartet:** Die Einrichtung steckt in `compose.yaml` (schon im Repository) und in den Volumes (gehören nicht ins Repository).

## Lektion 8: Stimmt die Vorhersage?

### 0–25 Messen

Zu zweit. Auftrag an der Wandtafel als Tabelle:

| Film | Unser Bericht (Browser-Profil) | Jellyfin im Browser | Browser |
|---|---|---|---|
| Direct Play H264 AAC | | | |
| HEVC 10bit AC3 Surround | | | |
| H264 DTS Audio | | | |
| H264 ASS Subtitles | | | |

Vorgehen pro Film:

1. Film abspielen.
2. Im Player: Zahnrad, **Wiedergabeinfo**. Notieren: Wiedergabemethode (Direkte Wiedergabe, Direct Stream, Transkodierung) und Grund.
3. Parallel im Terminal: `docker stats`. Beim Transkodieren springt die CPU von Jellyfin hoch. (Beenden mit Ctrl+C.)

Kurz die drei Wiedergabemethoden erklären:

| Methode | Was der Server macht | Last |
|---|---|---|
| Direkte Wiedergabe | schickt die Datei, wie sie ist | keine |
| Direct Stream | packt um (z. B. `.mkv` in einen anderen Container), wandelt aber nichts | wenig |
| Transkodierung | wandelt Video oder Ton um | hoch |

Was in Chrome in der Regel herauskommt (vorher selbst prüfen und deine Tabelle bereithalten):

- **H264 AAC:** direkt.
- **HEVC 10bit AC3:** Ton wird umgewandelt (AC3 kann Chrome nicht), Video hängt von Laptop und Grafikkarte ab.
- **DTS:** Ton wird umgewandelt, in jedem Browser.
- **ASS:** meist direkt, und der gelbe Untertitel ist trotzdem da. **Fragen:** «Wie geht das?» **Erwartet:** Der Browser zeichnet den Untertitel selbst, der Server muss ihn nicht einbrennen.

### 25–40 Code anpassen

Auftrag: das Profil «Browser» in `catalogue.py` so ändern, dass der Bericht zur gemessenen Tabelle passt. Für Chrome ohne HEVC zum Beispiel:

```python
    ClientProfile(
        name="Browser",
        video_codecs={"h264"},
        audio_codecs={"aac"},
        subtitle_codecs={"subrip", "ass"},
    ),
```

Wer Safari oder Firefox hat: eigenes Profil mit eigenem Namen anlegen, z. B. `"Safari"`.

Ausführen, vergleichen, Commit «Browser-Profil gemessen», push.

### 40–45 Besprechen

**Fragen:** «Warum haben nicht alle Gruppen dieselbe Tabelle?» **Erwartet:** anderer Browser, anderer Laptop, andere Hardware.

**Sagen:** «Der Film allein entscheidet nicht, ob umgewandelt wird. Der Client entscheidet mit. Deshalb sind unsere Regeln Daten. Und: Unser Code hat eine plausible Antwort geliefert, die erst die Messung widerlegt hat. Genau das passiert mit KI-Code jeden Tag.»

*Pause.*

## Lektion 9: Eigener Code im Container

### 0–15 Dockerfile

**Sagen:** «Jellyfin kommt als fertiges Image. Jetzt bauen wir unser eigenes.»

Neue Datei `Dockerfile` (ohne Endung, grosses D), **Tippen**:

```dockerfile
# Bauplan für ein Image, das den Gesundheitsbericht ausführt.
FROM python:3.13-slim
WORKDIR /app
COPY *.py .
CMD ["python", "health_report.py"]
```

Zeile für Zeile:

| Zeile | Bedeutung |
|---|---|
| `FROM` | Wir starten vom Python-Image von heute Morgen |
| `WORKDIR /app` | Ordner im Image, in dem alles Weitere passiert |
| `COPY *.py .` | unsere Python-Dateien ins Image |
| `CMD` | was beim Start des Containers läuft |

```
docker build -t health-report .
docker run --rm health-report
```

**Fragen:** «Ich ändere jetzt `catalogue.py` und starte `docker run` nochmals. Was sehe ich?» **Erwartet:** den alten Stand, das Image ist ein Foto. Neu bauen, dann stimmt es.

### 15–30 Ins Lab einbauen

In `compose.yaml` unter `services:` einen zweiten Dienst ergänzen, auf derselben Einrückung wie `jellyfin:`:

```yaml
  health-report:
    build: .
```

Oben im Kommentar ergänzen:

```yaml
# Bericht ausführen mit:       docker compose run --rm health-report
```

**Tippen:**

```
docker compose run --rm health-report
```

Compose baut das Image beim ersten Mal selbst. Hinweis: Wer `docker compose up -d` macht, startet den Bericht auch einmal mit; er läuft durch und beendet sich. Das ist in Ordnung.

Commit «Bericht als Container», push. **Sagen:** «Jetzt beschreibt euer Repository das ganze Lab: Server, Programm und wie man beides startet. Wer es klont, die Filme dazulegt und `docker compose up -d` tippt, hat dasselbe wie ihr.»

### 30–45 KI-Vergleich

Auftrag: «Bitte die KI um ein Dockerfile für `health_report.py`. Vergleicht es zu zweit Zeile für Zeile mit unserem. Was ist falsch, was ist unnötig, was ist besser?»

Typische Befunde zum Besprechen:

| KI schreibt | Beurteilung |
|---|---|
| `FROM python:latest` oder `python:3.12` | Keine feste oder eine andere Version als unsere |
| `COPY requirements.txt .` und `RUN pip install -r requirements.txt` | Datei gibt es nicht, Build bricht ab. Wir haben keine Pakete. |
| `COPY . .` | kopiert auch `media/` ins Image, unnötig gross |
| `ENV PYTHONUNBUFFERED=1` | nützlich bei Servern, hier unnötig |
| `RUN useradd …` und `USER …` | gute Praxis für Server, für ein Skript dieser Grösse nicht nötig |
| `EXPOSE 8000` | unser Programm hat keinen Port |

**Sagen:** «Die KI schreibt ein Dockerfile für ein *typisches* Projekt. Eures ist nicht typisch. Wer es nicht lesen kann, merkt das erst, wenn der Build abbricht, oder nie.»

## Lektion 10: Review und Abschluss

### 0–25 Walkthroughs

Drei bis vier Personen, je fünf Minuten am Beamer:

1. Die eigene Übersicht aus Lektion 6 ausführen und erklären.
2. Das gemessene Browser-Profil zeigen.
3. `git log --oneline` zeigen und einen Commit auf GitHub öffnen.

Fragen dazu (eine pro Person reicht):

- «Was gibt `transcoding_reasons` für einen Film ohne Audiospur zurück?» **Erwartet:** keine Audio-Gründe, die Schleife sieht einfach keine Audiospur.
- «Welcher Commit hat die ASS-Regel gebracht? Wie findest du ihn?»
- «Was passiert mit deinem Jellyfin-Benutzer, wenn du `docker compose down` machst?»
- «Warum steht `media/` in der `.gitignore`?»

### 25–35 Aufräumen

```
git status
git add .
git commit -m "Stand Ende Termin 3"
git push
docker compose down
```

Alle kontrollieren auf GitHub, ob der letzte Commit da ist.

### 35–45 Abschluss

Was haben wir heute gemacht? Zusammen an der Wandtafel sammeln: Git (lokal, GitHub), Docker (Image, Container, Port, Volume, Compose, Dockerfile), Module, Sets, Regeln als Daten, Vorhersage gegen Messung.

**Sagen:** «Am 19. Dezember tippen wir die Filme nicht mehr ab. Das Programm fragt `ffprobe` selbst und liest die Antwort als JSON. Dann funktioniert der Bericht auch für eure eigene Mediathek.»

Keine Pflichtaufgabe. Wer will: einen eigenen Film nach `media/movies/` legen und schauen, was Jellyfin damit macht.
