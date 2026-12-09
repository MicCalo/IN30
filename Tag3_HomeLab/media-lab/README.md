# Media-Lab

Eine kleine Mediathek mit Jellyfin in Docker und ein Python-Programm, das vorhersagt,
welche Filme der Server umwandeln (transkodieren) muss.

## Starten

1. Docker Desktop starten.
2. Im Terminal in diesem Ordner: `docker compose up -d`
3. Im Browser: http://localhost:8096
4. Gesundheitsbericht: `python health_report.py` (macOS: `python3`)

## Ordner

- `media/movies/`: vier Testfilme, je 20 Sekunden (nicht im Repository)
- `compose.yaml`: welche Container zum Lab gehören
- `health_report.py`: der Gesundheitsbericht
