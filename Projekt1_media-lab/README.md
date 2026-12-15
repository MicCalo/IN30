# Media-Lab

Eine kleine Mediathek mit Jellyfin in Docker und ein Python-Programm, das vorhersagt,
welche Filme der Server umwandeln (transkodieren) muss.

Zwei Container arbeiten mit demselben Ordner `media/`:

- `jellyfin`: der Medienserver (Image `jellyfin/jellyfin:12.4`), Web-Oberfläche auf Port 8096
- `health-report`: liest die Filme mit ffprobe aus, schreibt die Metadaten nach `meta-data/` und gibt den Gesundheitsbericht aus

## Starten

1. Docker Desktop starten.
2. Im Terminal in diesem Ordner: `docker compose up -d`
   Das startet Jellyfin und lässt `health-report` einmal durchlaufen.
3. Im Browser: http://localhost:8096
4. Gesundheitsbericht ansehen: `docker logs projekt1_media-lab-health-report-1`
5. Nach einer Code-Änderung neu bauen und den Bericht erneut ausführen:
   `docker compose run --rm --build health-report`

## Ohne Docker

`health_report.py` lässt sich auch direkt starten: `python health_report.py` (macOS: `python3`).
Dafür muss `ffprobe` auf dem Rechner installiert sein und im PATH liegen.

## Ordner und Dateien

- `media/movies/`: vier Testfilme, je 20 Sekunden
- `meta-data/`: von ffprobe erzeugte JSON-Dateien, eine pro Film (vom Container geschrieben, auf dem Rechner sichtbar)
- `compose.yaml`: welche Container zum Lab gehören, welche Ordner sie sehen
- `Dockerfile`: Image für `health-report` (Python mit ffmpeg, damit ffprobe verfügbar ist)
- `health_report.py`: der Gesundheitsbericht
- `extract_metadata.py`: ruft ffprobe auf und schreibt die JSON-Dateien
- `media_files.py`: sucht die Filme im Ordner `media/`
- `catalogue.py`, `models.py`, `colors.py`: Filmliste, Datenmodelle, Farben für die Ausgabe
