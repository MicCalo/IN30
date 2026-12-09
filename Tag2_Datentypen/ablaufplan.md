# Termin 2: Syntax, Datentypen, Datenstrukturen (Mi, 9. Dezember, 5 Lektionen)

## Ziele des Abends

Am Ende des Abends können alle Teilnehmenden:

1. eine Fehlermeldung (Traceback) lesen: Zeile, Fehlertyp, Ursache.
2. die Grunddatentypen (`int`, `float`, `str`, `bool`, `None`) unterscheiden und vorhersagen, was ein kurzer Ausdruck ergibt.
3. eine Funktion mit `if`/`elif`/`else` lesen, im Debugger Schritt für Schritt durchlaufen und erweitern.
4. verschachtelte Listen und Dictionaries lesen und durchlaufen.
5. erklären, was eine Dataclass mit Type Hints gegenüber einem Dictionary bringt.

## Durchgehendes Beispiel: die eigene Mediathek

Den ganzen Abend arbeiten wir mit den Daten einer Mediathek, wie sie ein Mediaserver (z. B. Jellyfin) sieht: Jede Datei hat mehrere **Spuren** (Video, Audio, Untertitel), jede Spur einen **Codec**. Die Leitfrage: **«Welche Filme muss der Server umwandeln (transkodieren), weil der Fernseher sie nicht direkt abspielen kann?»**

Die Daten sind vereinfacht nach der Ausgabe von `ffprobe` und stehen direkt im Code. Die Teilnehmenden brauchen weder ffmpeg noch einen Server. Die Filmtitel sind die freien Blender-Filme (CC BY). Damit ist der Boden gelegt für die Projektidee «Library health report»: Am 19. Dezember (Dateien, JSON) lesen wir echte `ffprobe`-Ausgaben ein.

## Vorbereitung

- Die Skripte `01_datentypen.py` bis `05_fehlersuche.py` am bekannten Ablageort bereitstellen (getestet mit Python 3.13).
- Für die Demo in Lektion 1 auf deinem Laptop ffmpeg installieren und einen Film bereithalten (z. B. Big Buck Bunny), um einmal echtes `ffprobe` zu zeigen. Optional, ein Screenshot tut es auch.
- In VS Code bei allen: Einstellung **«Python › Analysis: Type Checking Mode»** auf `basic` stellen. Sonst meldet VS Code in Lektion 4 die Tippfehler nicht. Am einfachsten schon in Lektion 2 erledigen, wenn alle den Debugger öffnen.
- `zahlenraten.py` vom letzten Mal bereithalten.

## Ablauf

Pausen nach eurer üblichen Regelung, am besten nach Lektion 2 und nach Lektion 4. Lektion 1 und 2 sind der erste Block (Syntax, Datentypen, Debuggen), Lektion 3 bis 5 der zweite (Datenstrukturen, Typisierung).

### Lektion 1: Fehlermeldungen lesen und Datentypen

| Zeit | Was | Wie |
|---|---|---|
| 0–15 | Rückblick und Aufwärmen (KI-frei) | `zahlenraten.py` starten, `abc` eingeben. Zu zweit den Traceback lesen: In welcher Zeile? Welcher Fehlertyp? Warum? Dann gemeinsam beheben: `try`/`except ValueError` mit `continue`. Faustregel an die Wandtafel: **Traceback von unten nach oben lesen.** |
| 15–25 | Aufhänger Mediathek | Wer hat Netflix, Plex oder Jellyfin? Kurz erklären: Container (`.mkv`, `.mp4`), Spuren, Codecs. Live `ffprobe` auf einen Film zeigen. «Warum ruckelt der Film auf dem alten Fernseher? Weil der Server umwandeln muss. Heute schreiben wir ein Programm, das das vorher erkennt.» |
| 25–45 | Datentypen vorhersagen (KI-frei) | `01_datentypen.py` zeigen, zu zweit für jede `print`-Zeile die Ausgabe auf Papier vorhersagen. Dann ausführen und vergleichen. Besprechen: `/` gegen `//` und `%`, `str(year) + "1"`, `"1080" * 2`. Die letzte Zeile stürzt bewusst ab: wieder den Traceback lesen. Kernsatz: **Was aus `input()` oder einer Datei kommt, ist Text.** |

### Lektion 2: Kontrollstrukturen, Funktionen und Debugger

Zeitpuffer für Lektion 2 und 3: Wenn das Live-Coding länger dauert, die letzte Regel (bzw. das Set) nicht mehr tippen, sondern in der fertigen Datei zeigen. Wenn es schneller geht, gibt es in beiden Skripten Zusatzaufgaben (siehe «Reserve» unten).

| Zeit | Was | Wie |
|---|---|---|
| 0–20 | Input mit Live-Coding | `02_funktionen.py` gemeinsam entwickeln, alle schreiben mit: `format_duration` (Rechnen mit `//` und `%`, f-String mit `:02d`), dann `needs_transcoding` mit `if`, `!=`, `in`, `return`. |
| 20–30 | Debugger | Breakpoint in `needs_transcoding` setzen, mit «Python Debugger: Debug Python File» starten, Schritt für Schritt (F10, F11), Variablen im Seitenfenster anschauen. Alle machen es einmal selbst. Dabei die Einstellung `basic` für Lektion 4 setzen. |
| 30–45 | Selbst verändern (ohne KI) | Aufgaben 1 und 2 unten im Skript für alle, Aufgabe 3 für die Schnellen. Wer feststeckt, setzt einen Breakpoint statt zu raten. |

### Lektion 3: Listen und Dictionaries

| Zeit | Was | Wie |
|---|---|---|
| 0–10 | Vorhersagen (KI-frei) | Nur die Daten aus `03_mediathek.py` zeigen. Aufgabe 1 im Skript: Was ergibt `library[1]["streams"][2]["codec_name"]`? Und `library[2]["streams"][3]["language"]`? (Die zweite gibt einen `KeyError`: Nicht jede Spur hat eine Sprache.) |
| 10–30 | Input mit Live-Coding | Ab `03_mediathek_start.py` gemeinsam entwickeln, alle schreiben mit: Liste von Dictionaries, verschachtelte `for`-Schleifen, `.get()` mit Vorgabewert, Zählen mit einem Dictionary, kurz List Comprehension und Set. Hinweis: Die Reihenfolge im Set ist zufällig. |
| 30–45 | Üben (ohne KI) | Aufgaben 2 und 3 im Skript für alle, Aufgabe 4 für die Schnellen. Danach dürfen die Schnellen eine eigene Frage an die Mediathek stellen und lösen. |

### Lektion 4: Dataclasses und Type Hints, dann bauen mit KI

Das ist eigentlich Stoff vom 12. Dezember. Weil die Klasse Vorkenntnisse hat, kommt er schon heute, und der Samstag hat mehr Luft für Git.

| Zeit | Was | Wie |
|---|---|---|
| 0–15 | Input | `04_dataclasses.py` neben `03_mediathek.py` legen: dieselben Daten, aber als eigene Typen. Zeigen: `@dataclass`, Type Hints (`str`, `int`, `str \| None`, `list[Stream]`), Vorgabewerte, Autovervollständigung mit `.`. Dann die zwei auskommentierten Zeilen am Ende einkommentieren: VS Code meldet den Fehler **vor** dem Ausführen. Beim Dictionary fällt `"file_nme"` erst zur Laufzeit als `KeyError` auf. |
| 15–40 | Bauen mit KI | Auftrag: ein **Gesundheitsbericht** für die Mediathek aus `04_dataclasses.py`. Zuerst auf Papier spezifizieren (5 Minuten): Was soll pro Datei ausgegeben werden? Welche Gründe für Transkodieren gibt es? Was gilt als «in Ordnung»? Erst dann die KI bauen lassen. **Regel wie immer:** Nur übernehmen, was man erklären kann. |
| 40–45 | Kurzer Check | Zwei Personen zeigen ihre Ausgabe. Stimmt sie mit der eigenen Spezifikation überein? |

### Lektion 5: Fehlersuche und Abschluss

| Zeit | Was | Wie |
|---|---|---|
| 0–25 | Fehlersuche (KI-frei) | `05_fehlersuche.py`: Ein Gesundheitsbericht, den «eine KI geschrieben hat», mit drei Fehlern. Die erwartete Ausgabe steht oben im Skript. Zu zweit: ausführen, Traceback lesen, beheben, dann mit dem Debugger die zwei stillen Fehler finden. Lösung siehe unten. |
| 25–35 | Walkthroughs | Zwei bis drei Personen erklären ihren KI-Gesundheitsbericht aus Lektion 4 (eine Minute, Zeile für Zeile). Gute Frage dazu: «Hätte deine KI-Version dieselben Fehler gemacht?» |
| 35–45 | Abschluss | Was haben wir heute gemacht? Ausblick auf Samstag, 12. Dezember: Git, damit der Code nicht mehr nur auf dem Laptop liegt. Keine Pflichtaufgabe. |

## Reserve, falls es schneller geht

Die Klasse hat Vorkenntnisse, also gut möglich. Die Reserve ist so gebaut, dass sie nichts vom Samstag vorwegnimmt.

- **Lektion 2:** Zusatzaufgaben 4 bis 6 in `02_funktionen.py`. Aufgabe 5 (Abfrage mit `while` und `input()`) eignet sich auch für alle: Sie verbindet Lektion 1 (Text gegen Zahl) mit Lektion 2, und bei «zehn» stürzt das Programm wieder ab.
- **Lektion 3:** Zusatzaufgaben 5 bis 8 in `03_mediathek.py`. Aufgabe 6 (Dictionary mit Listen) ist die wertvollste: Sie verlangt, eine Datenstruktur selbst zu entwerfen. Gut als gemeinsame Aufgabe mit Besprechung, wenn alle fertig sind.
- **KI-Vergleich** (beliebig dehnbar): Eine gelöste Aufgabe von der KI anders lösen lassen und zu zweit entscheiden, welche Lösung lesbarer ist und ob beide dasselbe liefern.
- **Ganzer Abend zu schnell:** Lektion 4 früher beginnen und die KI-Bauphase ausbauen, z. B. den Gesundheitsbericht zusätzlich als Markdown-Tabelle ausgeben lassen.

## Lösung zu `05_fehlersuche.py`

| Fehler | Symptom | Ursache | Korrektur |
|---|---|---|---|
| 1 | Absturz mit `KeyError: 'language'` | Die ASS-Spur von Sintel hat keine Sprache | `stream.get('language', 'unbekannt')` |
| 2 | Big Buck Bunny: «Bitrate zu hoch», obwohl nur 8 Mbit/s | Text wird mit Text verglichen, Buchstabe für Buchstabe: `"8000000" > "20000000"`, weil `"8" > "2"` | `MAXIMUM_BIT_RATE = 20_000_000` und `int(stream["bit_rate"]) > MAXIMUM_BIT_RATE` |
| 3 | Tears of Steel: ASS-Untertitel fehlt | `return problems` nach DTS bricht die Schleife zu früh ab | Diese Zeile löschen |

Fehler 2 ist typisch für KI-Code: Die KI hat den `TypeError` aus `"8000000" > 20000000` «behoben», indem sie die Grenze auch zum Text gemacht hat. Läuft, sieht plausibel aus und ist falsch. Das ist der Bogen zurück zu Lektion 1: **Was aus einer Datei kommt, ist Text.**

## Material

- [01_datentypen.py](01_datentypen.py): Datentypen vorhersagen (Lektion 1)
- [02_funktionen.py](02_funktionen.py): Kontrollstrukturen, Funktionen, Debugger (Lektion 2)
- [03_mediathek_start.py](03_mediathek_start.py): nur die Daten, Startpunkt für das Live-Coding (Lektion 3)
- [03_mediathek.py](03_mediathek.py): Listen und Dictionaries, fertige Fassung (Lektion 3)
- [04_dataclasses.py](04_dataclasses.py): Dataclasses und Type Hints (Lektion 4)
- [05_fehlersuche.py](05_fehlersuche.py): Fehlersuche mit drei eingebauten Fehlern (Lektion 5)
