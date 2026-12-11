# Docker von null: Schritt für Schritt auf Windows und Linux

Für dich zum Durchspielen vor Samstag. Du machst genau das, was die Klasse am Samstag macht, nur in Ruhe und mit allen Erklärungen. Rechne mit gut einer Stunde, ohne Installation.

Teil 1 ist für Windows und Linux verschieden (Installation). Ab Teil 2 sind die Befehle auf beiden gleich, Unterschiede sind markiert.

**Mein Vorschlag:** Zuerst alles auf Windows (so sehen es die Studierenden), dann auf dem Linux-Laptop wiederholen. Auf Linux geht es schneller, weil du dann schon weisst, was passiert.

---

## Teil 0: Was ist Docker? (5 Minuten lesen)

Ein Programm braucht mehr als seinen Code: die richtige Python-Version, Bibliotheken, Systemdateien. Auf jedem Rechner ist das ein bisschen anders, darum «läuft es bei mir, aber nicht bei dir».

Docker packt das Programm **mit allem, was es braucht**, in eine Kiste. Die Kiste läuft auf jedem Rechner mit Docker gleich.

Vier Begriffe, mehr braucht es am Samstag nicht:

| Begriff | Bild | Beispiel |
|---|---|---|
| **Image** | Bauplan, unveränderlich. Wird einmal heruntergeladen. | `jellyfin/jellyfin:12.4` |
| **Container** | ein laufendes Exemplar eines Images. Kann man starten, stoppen, wegwerfen. | dein Jellyfin-Server |
| **Port** | Tür von deinem Rechner in den Container | `8096:8096` |
| **Volume** | Ordner, der den Container überlebt | Jellyfin-Einstellungen, die Filme |

Vergleich, der meist hilft: Image = Installations-DVD, Container = installiertes, laufendes Programm. Nur dass das «Installieren» eine Sekunde dauert und nichts auf deinem Rechner verändert.

**Warum braucht Windows dafür «WSL»?** Container sind eine Linux-Technik. Auf Linux laufen sie direkt. Auf Windows (und macOS) startet Docker Desktop im Hintergrund ein kleines Linux, auf Windows über WSL 2 («Windows Subsystem for Linux»). Davon merkst du im Alltag nichts, ausser bei der Installation.

---

## Teil 1a: Installation auf Windows

### Voraussetzungen

- Windows 11 (23H2 oder neuer) oder Windows 10 (22H2), 64 Bit
- mindestens 8 GB RAM
- Virtualisierung im BIOS eingeschaltet (bei fast allen neueren Laptops schon der Fall)

Prüfen: Task-Manager (Ctrl+Shift+Esc), Reiter «Leistung», «CPU». Unten rechts muss «Virtualisierung: Aktiviert» stehen.

### Schritt 1: WSL installieren

PowerShell **als Administrator** öffnen (Startmenü, «PowerShell» eingeben, Rechtsklick, «Als Administrator ausführen»):

```
wsl --install
```

Wenn WSL schon da ist, meldet es das. Sonst lädt es WSL und ein Ubuntu herunter. **Danach neu starten.**

Nach dem Neustart öffnet sich eventuell ein Ubuntu-Fenster und fragt nach Benutzername und Passwort. Etwas Einfaches eingeben, das Fenster dann schliessen. Für Docker brauchst du dieses Ubuntu nicht.

Kontrolle in einer normalen PowerShell:

```
wsl --version
```

Die WSL-Version muss 2.1.5 oder höher sein. Sonst: `wsl --update`.

### Schritt 2: Docker Desktop installieren

1. Installer von https://www.docker.com/products/docker-desktop herunterladen («Download for Windows – AMD64»).
2. `Docker Desktop Installer.exe` starten.
3. Auf der Seite «Configuration» das Häkchen bei **«Use WSL 2 instead of Hyper-V»** lassen.
4. Durchklicken, «Close».
5. Docker Desktop über das Startmenü starten.
6. Die Lizenzbedingungen akzeptieren. Docker Desktop ist gratis für private Nutzung, Ausbildung und kleine Firmen (unter 250 Mitarbeitende und unter 10 Mio. USD Umsatz).
7. Anmelden ist **nicht nötig**: «Skip» bzw. «Continue without signing in». Fragebogen überspringen.

Docker Desktop läuft, wenn unten links «Engine running» steht und das Wal-Symbol in der Taskleiste ruhig ist.

### Schritt 3: Prüfen

PowerShell (normal, nicht als Admin) oder das Terminal in VS Code:

```
docker version
```

Du siehst zwei Blöcke, **Client** und **Server**. Fehlt «Server» oder kommt eine Fehlermeldung mit «daemon», ist Docker Desktop nicht gestartet.

Weiter mit Teil 2.

---

## Teil 1b: Installation auf Linux

Auf Linux brauchst du kein Docker Desktop. Du installierst direkt die **Docker Engine**, das ist der eigentliche Motor, den Docker Desktop auf Windows im Hintergrund auch verwendet.

### Schritt 1: Installieren

Für einen Entwicklungs-Laptop ist das offizielle Installationsskript am einfachsten. Es erkennt Ubuntu, Debian, Fedora usw. selbst:

```
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

Wer sehen will, was das Skript tun wird: zuerst `sudo sh get-docker.sh --dry-run`.

Das installiert Docker Engine, die Befehlszeile `docker` und das Compose-Plugin (`docker compose`).

**Wichtig:** Nicht das Paket `docker.io` oder `docker-compose` aus der Distribution nehmen. Die sind oft veraltet, und `docker compose` (mit Leerzeichen) fehlt dann.

### Schritt 2: Docker ohne `sudo`

Sonst musst du vor jeden Befehl `sudo` schreiben:

```
sudo usermod -aG docker $USER
```

Danach **abmelden und wieder anmelden** (oder neu starten). Nur ein neues Terminal reicht nicht.

Hinweis: Wer in der Gruppe `docker` ist, hat faktisch Root-Rechte auf dem Rechner. Auf deinem eigenen Laptop ist das in Ordnung.

### Schritt 3: Prüfen

```
docker version
docker compose version
```

Zwei Blöcke (Client und Server) und eine Compose-Version, z. B. `v2.x` oder höher. Kommt `permission denied ... docker.sock`: Schritt 2 noch nicht wirksam, abmelden und wieder anmelden.

Falls der Server fehlt:

```
sudo systemctl enable --now docker
```

---

## Teil 2: Erste Container (gleich auf Windows und Linux)

Das ist Lektion 5 vom Samstag. Öffne VS Code mit dem Ordner `media-lab` (aus `media-lab.zip` entpackt) und darin das Terminal (Ctrl+ö bzw. «Terminal», «New Terminal»).

Auf Windows lohnt es sich, Docker Desktop daneben offen zu haben: Bei jedem Schritt siehst du dort unter «Containers» und «Images», was passiert. Auf Linux gibt es diese Oberfläche nicht, dort schaust du mit `docker ps` und `docker images`.

### 2.1 Hallo Docker

```
docker run hello-world
```

Was passiert, steht im Text selbst:

1. Docker findet das Image `hello-world` nicht lokal und lädt es von Docker Hub (dem «App Store» für Images).
2. Docker startet daraus einen Container.
3. Der Container gibt den Text aus und beendet sich.

Nochmals ausführen: Jetzt kommt kein Download mehr, das Image ist schon da.

```
docker ps
docker ps -a
```

`docker ps` zeigt laufende Container: keine. `docker ps -a` zeigt auch beendete: zwei `hello-world`-Container mit Zufallsnamen. Die liegen jetzt herum. Darum gleich `--rm`.

### 2.2 Python ohne Installation

```
docker run -it --rm python:3.13-slim python
```

- `-it`: «ich will tippen» (interaktiv, mit Terminal)
- `--rm`: Container nach dem Beenden automatisch wegräumen
- `python:3.13-slim`: Image (Name:Version), «slim» ist die kleine Variante
- `python`: das Programm, das im Container starten soll

Du bist jetzt in einem Python im Container:

```python
import sys
sys.version
exit()
```

Ergebnis: `'3.13.x ...'`, egal welche Python-Version auf deinem Rechner ist. Das ist die Kernidee von Docker.

### 2.3 Webserver mit Port und Volume

Im Terminal im Ordner `media-lab` (wichtig, wegen `./media`):

```
docker run -d --rm --name web -p 8080:8000 -v ./media:/srv:ro python:3.13-slim python -m http.server -d /srv
```

Im Browser: http://localhost:8080. Du siehst den Ordner `movies` mit den vier Testfilmen.

Der Befehl Stück für Stück:

| Teil | Bedeutung |
|---|---|
| `-d` | im Hintergrund laufen lassen (detached), das Terminal bleibt frei |
| `--rm` | beim Stoppen wegräumen |
| `--name web` | eigener Name statt Zufallsname |
| `-p 8080:8000` | Port 8080 **auf deinem Rechner** führt zu Port 8000 **im Container**. Links immer «aussen», rechts «innen». |
| `-v ./media:/srv:ro` | dein Ordner `media` erscheint im Container als `/srv`, nur lesend (`ro`) |
| `python -m http.server -d /srv` | im Container: Pythons eingebauter Webserver, liefert `/srv` aus |

Falls Windows bei `-v ./media` meckert, mit vollem Pfad: `-v "${PWD}/media:/srv:ro"` (PowerShell). Auf Linux: `-v "$PWD/media:/srv:ro"`.

Jetzt umschauen:

```
docker ps
docker logs web
```

`docker logs` zeigt, was der Server ausgibt: deine Browser-Zugriffe, z. B. `"GET /movies/ HTTP/1.1" 200`.

```
docker stop web
docker ps
```

Weg, und dank `--rm` auch aus `docker ps -a` verschwunden.

**Ausprobieren:** Denselben Befehl ohne `-p 8080:8000` starten. Der Server läuft (`docker ps`), aber im Browser kommt nichts. Die Tür fehlt. Danach `docker stop web`.

---

## Teil 3: Das Media-Lab mit Docker Compose

Das ist Lektion 7. Ein langer `docker run`-Befehl ist mühsam. **Docker Compose** schreibt ihn in eine Datei: `compose.yaml`.

### 3.1 Die Datei lesen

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

Vergleich mit Teil 2.3: `image` ist das Image, `ports` ist `-p`, `volumes` ist `-v`. Neu sind die **benannten Volumes** `jellyfin-config` und `jellyfin-cache`: Statt eines Ordners auf deinem Rechner verwaltet Docker den Speicherplatz selbst. Darin speichert Jellyfin Benutzer, Einstellungen und seine Datenbank.

### 3.2 Starten

Im Ordner `media-lab`:

```
docker compose up -d
```

Beim ersten Mal lädt Docker das Jellyfin-Image (ca. 750 MB, auf Linux mit ARM-Prozessor kleiner). Danach:

```
docker compose ps
```

Status `Up` oder `running`. Nach etwa 10 Sekunden im Browser: http://localhost:8096

### 3.3 Jellyfin einrichten

1. Sprache: Deutsch, «Weiter».
2. Benutzer: Name und Passwort. Nur lokal, darf einfach sein.
3. **Mediathek hinzufügen:** Inhaltstyp **Filme**, Anzeigename «Filme». Bei «Ordner» auf **+** und `/media/movies` auswählen bzw. eingeben.
   Das ist der Pfad **im Container**. `C:\...\media-lab\media\movies` kennt Jellyfin nicht, es sieht nur, was ihm per Volume hineingereicht wird.
   Sprache Deutsch, Land Schweiz, Rest Vorgabe, «OK».
4. Metadaten-Sprache: Vorgabe. Fernzugriff: Vorgabe. «Fertig».
5. Anmelden.

Nach ein paar Sekunden erscheinen vier Filme mit grauem Platzhalter statt Cover (es sind keine echten Filme). Wenn nicht: links Menü, Dashboard, «Bibliotheken», «Alle Bibliotheken scannen».

### 3.4 Container sind Wegwerfware

```
docker compose down
docker compose ps
```

Container weg. Jetzt wieder:

```
docker compose up -d
```

Browser neu laden: Dein Benutzer und die Filme sind noch da. Warum? Sie liegen im Volume `jellyfin-config`, nicht im Container. Merksatz für Samstag: **Was bleiben soll, gehört in ein Volume.**

Zum Anschauen:

```
docker volume ls
```

Zeigt `media-lab_jellyfin-config` und `media-lab_jellyfin-cache` (Compose setzt den Ordnernamen davor).

### 3.5 Vorbereitung für Lektion 8: die Tabelle

Das ist der Teil, den ich dir in der Vorbereitung ans Herz gelegt habe. **Mach ihn auf Windows mit Chrome oder Edge**, so wie die Studierenden. Auf Linux verhalten sich Browser anders (Firefox auf Linux spielt je nach Distribution nicht einmal H264 ohne zusätzliche Codecs), dort sind die Ergebnisse für die Klasse nicht aussagekräftig.

Für jeden der vier Filme:

1. Film anklicken, abspielen.
2. Im Player unten rechts das **Zahnrad**, dann **«Wiedergabeinfo»** (Playback Info). Ein Kasten oben links zeigt die **Wiedergabemethode**: «Direkte Wiedergabe», «Direct Stream» oder «Transkodierung», bei Transkodierung mit Grund.
3. Gleichzeitig in einem zweiten Terminal:

   ```
   docker stats
   ```

   Die CPU springt nur **in den ersten ein, zwei Sekunden** nach dem Start hoch: Jellyfin wandelt den ganzen 20-Sekunden-Film so schnell wie möglich um und hat danach nichts mehr zu tun. Am deutlichsten ist es beim HEVC-Film (Video wird umgewandelt). Wird nur der Ton umgewandelt (DTS, AC3), sieht man kaum etwas, weil Ton wenig Rechenleistung braucht. Darum `docker stats` schon vor dem Klick auf Play laufen lassen und auf den Moment des Starts achten. Der Beweis ist die Wiedergabeinfo, die CPU ist nur die Illustration. Beenden mit Ctrl+C.

Notiere dir:

| Film | Wiedergabemethode | Grund laut Jellyfin |
|---|---|---|
| Direct Play H264 AAC | | |
| HEVC 10bit AC3 Surround | | |
| H264 DTS Audio | | |
| H264 ASS Subtitles | | |

Zusätzlich lohnt sich einmal:

```
docker compose logs -f jellyfin
```

während der DTS-Film läuft. Du siehst den ffmpeg-Befehl, mit dem Jellyfin umwandelt. Beenden mit Ctrl+C (Jellyfin läuft weiter, du hörst nur auf, zuzuschauen).

---

## Teil 4: Eigenes Image mit einem Dockerfile

Das ist Lektion 9. Lege dafür die Dateien aus `loesung/` in einen eigenen Ordner (oder baue sie wie im Regieplan Schritt für Schritt nach).

### 4.1 Dockerfile

Datei `Dockerfile` (ohne Endung):

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY *.py .
CMD ["python", "health_report.py"]
```

| Zeile | Bedeutung |
|---|---|
| `FROM` | Startpunkt: das Python-Image aus Teil 2 |
| `WORKDIR /app` | Ordner im Image, alle folgenden Schritte passieren dort |
| `COPY *.py .` | deine Python-Dateien ins Image kopieren |
| `CMD` | Befehl, der beim Start eines Containers läuft |

### 4.2 Bauen und starten

```
docker build -t health-report .
docker run --rm health-report
```

- `-t health-report`: Name für das neue Image
- `.` am Schluss: «der Bauplan und die Dateien liegen hier». Den Punkt vergisst man gern.

Du siehst den Gesundheitsbericht, diesmal aus dem Container.

**Ausprobieren:** In `catalogue.py` etwas ändern (z. B. einen Filmnamen) und nur `docker run --rm health-report` ausführen. Die Änderung fehlt: Das Image ist ein Foto vom Moment des Bauens. Erst nach `docker build ...` ist sie drin. Das ist am Samstag eine gute Frage an die Klasse.

### 4.3 Ins Lab einbauen

In `compose.yaml` den zweiten Dienst (steht in `loesung/compose.yaml` schon drin):

```yaml
  health-report:
    build: .
```

Dann:

```
docker compose run --rm health-report
```

Compose baut das Image selbst, wenn es fehlt. Nach einer Code-Änderung neu bauen lassen mit `docker compose run --rm --build health-report`.

Hinweis: `docker compose up -d` startet jetzt auch `health-report` einmal mit. Der läuft durch, gibt den Bericht in die Logs und beendet sich. Das ist kein Fehler.

---

## Teil 5: Aufräumen und Zurücksetzen

| Was | Befehl |
|---|---|
| Lab stoppen, Daten behalten | `docker compose down` |
| Lab stoppen und **Jellyfin zurücksetzen** (Benutzer, Mediathek weg) | `docker compose down -v` |
| Alle gestoppten Container, unbenutzten Netze und Build-Reste löschen | `docker system prune` |
| Zusätzlich alle nicht benutzten Images löschen (dann muss Jellyfin wieder herunterladen) | `docker system prune -a` |
| Wie viel Platz Docker braucht | `docker system df` |

`down -v` ist praktisch, um den Einrichtungsassistenten nochmals durchzuspielen, bevor du ihn am Beamer zeigst.

### USB-Stick für Samstag

```
docker save -o jellyfin.tar jellyfin/jellyfin:12.4
docker save -o python.tar python:3.13-slim
```

Laden auf einem anderen Rechner:

```
docker load -i jellyfin.tar
```

Achtung, das funktioniert nur für dieselbe Prozessor-Art. Ein Image von einem normalen Windows-Laptop (Intel/AMD) passt nicht auf einen Mac mit M-Chip. Mac-Nutzende müssen selbst herunterladen.

---

## Wenn etwas nicht geht

### Windows

| Meldung | Ursache und Lösung |
|---|---|
| `error during connect` / `cannot find the file specified ... dockerDesktopLinuxEngine` | Docker Desktop läuft nicht. Starten, warten bis «Engine running». |
| Docker Desktop: «WSL update required» oder «WSL 2 is not installed» | PowerShell als Admin: `wsl --update`, dann Docker Desktop neu starten. |
| Docker Desktop: «Virtualization support not detected» | Virtualisierung im BIOS/UEFI einschalten (heisst je nach Hersteller VT-x, AMD-V oder SVM). |
| `-v ./media` wird nicht gefunden oder der Ordner ist im Container leer | Nicht im Ordner `media-lab`. Mit `pwd` prüfen. Oder vollen Pfad: `-v "${PWD}/media:/srv:ro"`. |
| Port schon belegt (`port is already allocated`) | Ein anderer Container oder ein Programm nutzt ihn. `docker ps`, alten Container stoppen, oder links eine andere Zahl: `-p 8081:8000`. |
| Docker Desktop frisst viel RAM | Normal, das Linux im Hintergrund. Beenden über das Wal-Symbol, «Quit Docker Desktop», wenn du es nicht brauchst. |

### Linux

| Meldung | Ursache und Lösung |
|---|---|
| `permission denied while trying to connect to the Docker daemon socket` | Gruppe `docker` noch nicht aktiv: abmelden, anmelden. Prüfen mit `groups`, dort muss `docker` stehen. |
| `Cannot connect to the Docker daemon` | Dienst läuft nicht: `sudo systemctl enable --now docker`. |
| `docker: 'compose' is not a docker command` | Compose-Plugin fehlt, meist weil Docker aus den Distributions-Paketen kommt. Installation wie in Teil 1b. |
| Jellyfin sieht keine Filme | Pfad in Jellyfin muss `/media/movies` sein. Auf Fedora und anderen Systemen mit SELinux zusätzlich: in `compose.yaml` `./media:/media:ro,z` statt `./media:/media:ro`. |

### Überall

| Meldung | Lösung |
|---|---|
| `no configuration file provided: not found` | `docker compose` nicht im Ordner mit `compose.yaml` aufgerufen. |
| Jellyfin unter `localhost:8096` lädt nicht | 10 bis 20 Sekunden warten nach dem Start. Dann `docker compose logs jellyfin` lesen. |
| `docker build` meldet `failed to read dockerfile` | Datei heisst `Dockerfile.txt` (Windows blendet Endungen aus) oder `dockerfile`. Genau `Dockerfile`. |

---

## Spickzettel

```
docker run IMAGE                    Container starten
  -it  --rm  -d  --name NAME  -p AUSSEN:INNEN  -v ORDNER:PFAD:ro
docker ps        (-a für alle)      laufende Container
docker logs NAME                    Ausgaben eines Containers
docker stop NAME                    Container stoppen
docker images                       heruntergeladene Images
docker stats                        CPU und RAM live (Ctrl+C beendet)
docker build -t NAME .              Image aus Dockerfile bauen

docker compose up -d                alles aus compose.yaml starten
docker compose ps                   Status
docker compose logs -f DIENST       Ausgaben live
docker compose run --rm DIENST      einmal ausführen
docker compose down                 stoppen (Volumes bleiben)
docker compose down -v              stoppen und Volumes löschen
```

Quellen: [Docker Desktop für Windows installieren](https://docs.docker.com/desktop/install/windows-install/), [Docker Engine auf Ubuntu installieren](https://docs.docker.com/engine/install/ubuntu/), [Linux: Docker ohne sudo](https://docs.docker.com/engine/install/linux-postinstall/).
