## ffprobe
ffprobe -v quiet -print_format json -show_format -show_streams ./Downloads/BigBuckBunny_320x180.mp4

## docker
| Beschreibung                                                            | Kommando             |
|-------------------------------------------------------------------------|----------------------|
| Lab stoppen, Daten behalten                                             | docker compose down  |
| Lab stoppen und Jellyfin zurücksetzen (Benutzer, Mediathek weg)         | docker compose down -v |
| Alle gestoppten Container, unbenutzten Netze und Build-Reste löschen    | docker system prune  |
| Zusätzlich alle nicht benutzten Images löschen (dann muss Jellyfin wieder herunterladen)| docker system prune -a |
| Wie viel Platz Docker braucht                                           	|docker system df |