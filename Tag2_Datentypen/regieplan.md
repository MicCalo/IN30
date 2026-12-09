# Regieplan Termin 2 (Mi, 9. Dezember)

Dein Spickzettel für den Abend, Minute für Minute. Ergänzt den [Ablaufplan](ablaufplan.md): Dort stehen Ziele und Begründungen, hier steht, was du tippst, fragst und sagst.

Legende: **Sagen** = Kernsatz für die Klasse, **Fragen** = an die Zweiergruppen, 30 Sekunden Zeit, dann eine Gruppe antworten lassen, **Tippen** = Live-Coding am Beamer.

## Vor dem Unterricht (15 Minuten)

- [ ] Skripte `01_datentypen.py` bis `05_fehlersuche.py` und `03_mediathek_start.py` am Ablageort, Link an der Wandtafel
- [ ] Die Studierenden-Übersicht (Lernziele) bereit zum Zeigen
- [ ] VS Code: Schrift gross (Ctrl + `+` zwei-, dreimal), Terminal unten sichtbar
- [ ] Optional: ffmpeg installiert und ein Film für `ffprobe` bereit
- [ ] Eigene Type-Checking-Einstellung auf `basic` (für Lektion 4)
- [ ] Wandtafel: «Traceback von unten nach oben lesen» schon anschreiben

## Lektion 1: Fehlermeldungen lesen und Datentypen

### 0–5 Ankommen

Lernziele kurz zeigen (Studierenden-Übersicht). **Sagen:** «Heute lernt ihr, Code zu lesen und Fehler zu finden. Das ist das, was ihr braucht, wenn die KI Code liefert.»

### 5–15 Absturz von `zahlenraten.py` (KI-frei)

1. `zahlenraten.py` am Beamer starten, `abc` eingeben.
2. **Fragen:** «In welcher Zeile ist es passiert? Welcher Fehlertyp? Warum?»
   **Erwartet:** Zeile 9, `ValueError`, `int()` kann `"abc"` nicht in eine Zahl umwandeln.
3. **Sagen:** «Ein Traceback liest man von unten nach oben: Unten steht, *was* passiert ist, darüber, *wo*.»
4. **Tippen** (gemeinsam beheben, alle machen mit):

   ```python
   while True:
       try:
           guess = int(input("Dein Tipp: "))
       except ValueError:
           print("Bitte eine Zahl eingeben.")
           continue
       number_of_attempts += 1
   ```

5. **Fragen:** «Was macht `continue`?» **Erwartet:** zurück an den Anfang der Schleife, der Versuch zählt nicht.

Keine Vertiefung zu Exceptions, die kommen am 10. Februar.

### 15–25 Aufhänger Mediathek

1. **Fragen** (an alle, Hände hoch): «Wer schaut Netflix? Wer hat Plex oder Jellyfin zu Hause?»
2. **Sagen:** «Eine Videodatei ist ein Container, z. B. `.mkv` oder `.mp4`. Darin liegen mehrere Spuren: Video, eine oder mehrere Audiospuren, Untertitel. Jede Spur ist mit einem Codec gespeichert, z. B. H.264 oder HEVC für Video, AAC oder DTS für Ton.»
3. Optional live: `ffprobe -hide_banner "Big Buck Bunny.mp4"` und auf die `Stream #0:0`-Zeilen zeigen.
4. **Sagen:** «Kann der Fernseher einen Codec nicht, muss der Server den Film live umwandeln, also transkodieren. Das kostet Rechenleistung, und dann ruckelt es. Heute schreiben wir Schritt für Schritt ein Programm, das vorher erkennt, welche Filme betroffen sind.»

### 25–45 Datentypen vorhersagen (KI-frei)

1. `01_datentypen.py` am Beamer zeigen, **nicht ausführen**. Alle laden die Datei, aber führen sie noch nicht aus.
2. Zu zweit auf Papier für jede `print`-Zeile die Ausgabe aufschreiben (10 Minuten).
3. Dann ausführen und Zeile für Zeile vergleichen. Lösungen:

| Zeile | Ausgabe | Was besprechen |
|---|---|---|
| `print(title, year)` | `Big Buck Bunny 2008` | `print` setzt Leerzeichen zwischen die Werte |
| `type(...)` | `<class 'int'> <class 'float'> <class 'bool'> <class 'NoneType'>` | Die fünf Grundtypen. `None` heisst «kein Wert» |
| `duration_seconds / 60` | `9.941666666666666` | `/` gibt immer `float` |
| `// 60` und `% 60` | `9 min 56 s` | `//` ganzzahlig teilen, `%` Rest. Brauchen wir in Lektion 2 |
| f-String | `Big Buck Bunny (2008)` | So schreiben wir Text mit Werten zusammen |
| `title.upper(), len(title)` | `BIG BUCK BUNNY 14` | Leerzeichen zählen mit |
| `not is_hdr` | `True` | |
| `subtitle_language is None` | `True` | Auf `None` prüft man mit `is` |
| `year + 1` | `2009` | |
| `str(year) + "1"` | `20081` | `+` bei Text hängt an, rechnet nicht |
| `height * 2` | `10801080` | Text mal Zahl wiederholt den Text |
| `int(height) * 2` | `2160` | Umwandeln mit `int()` |
| `height > 720` | Absturz: `TypeError` | Traceback wieder von unten lesen |

4. **Sagen** (an die Wandtafel): **«Was aus `input()` oder einer Datei kommt, ist Text.»** Darauf kommen wir in Lektion 5 zurück.

## Lektion 2: Kontrollstrukturen, Funktionen, Debugger

### 0–20 Live-Coding `02_funktionen.py`

Alle legen eine leere Datei `02_funktionen.py` an und schreiben mit.

**Schritt 1: Dauer formatieren, zuerst ohne Funktion.**

**Fragen:** «Ein Film dauert 596 Sekunden. Wie kommen wir auf Minuten und Sekunden?» **Erwartet:** `// 60` und `% 60`.

```python
total_seconds = 596
hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60
print(f"{hours}:{minutes}:{seconds}")
```

Ausführen: `0:9:56`. **Fragen:** «Was sieht falsch aus?» **Erwartet:** Es fehlt die führende Null. Ändern auf `{minutes:02d}` und `{seconds:02d}`, das ergibt `0:09:56`. **Sagen:** «`02d` heisst: ganze Zahl, mindestens zwei Stellen, vorne mit Nullen auffüllen.»

**Schritt 2: In eine Funktion packen.**

```python
def format_duration(total_seconds):
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    return f"{hours}:{minutes:02d}:{seconds:02d}"


print(format_duration(596))
print(format_duration(888))
```

**Fragen:** «Was ist der Unterschied zwischen `return` und `print`?» **Erwartet:** `return` gibt den Wert zurück, damit man weiterarbeiten kann. `print` zeigt ihn nur an.

**Schritt 3: Muss der Film umgewandelt werden? Zuerst nur eine Regel.**

**Sagen:** «Faustregel: Browser und die meisten Fernseher spielen H.264 mit 8 Bit direkt ab. Alles andere muss umgewandelt werden.»

```python
def needs_transcoding(video_codec, bit_depth, audio_codec):
    if video_codec != "h264":
        return True
    return False


print("Big Buck Bunny", format_duration(596), needs_transcoding("h264", 8, "aac"))
print("Sintel", format_duration(888), needs_transcoding("hevc", 10, "ac3"))
print("Tears of Steel", format_duration(734), needs_transcoding("h264", 8, "dts"))
```

Ausführen: `False`, `True`, `False`. **Fragen:** «Stimmt das?» **Erwartet** (eventuell nachhelfen): Tears of Steel hat DTS-Ton, das können viele Fernseher nicht. Das Programm läuft also, liefert aber eine falsche Antwort.

**Schritt 4: Regeln ergänzen.**

```python
    if bit_depth > 8:
        return True
    if audio_codec in ("dts", "truehd"):
        return True
```

**Fragen:** «Was macht `in` hier?» **Erwartet:** Prüft, ob der Wert einer aus der Liste ist. **Fragen:** «Was passiert mit den Regeln weiter unten, sobald eine Regel `return True` macht?» **Erwartet:** Sie werden nicht mehr geprüft, die Funktion ist fertig.

Wenn die Zeit knapp ist: Schritt 4 nicht tippen, sondern in der fertigen Datei zeigen.

### 20–30 Debugger

1. **Tippen:** Breakpoint auf `if video_codec != "h264":` setzen (roter Punkt links neben der Zeilennummer).
2. Starten über den Pfeil neben dem Play-Knopf: «Python Debugger: Debug Python File».
3. Zeigen: Variablen links (`video_codec`, `bit_depth`), F10 = nächste Zeile, F11 = in die Funktion hinein, F5 = weiter bis zum nächsten Breakpoint.
4. **Fragen** (während der Debugger beim Aufruf von Sintel steht): «Welche Zeile kommt als Nächstes?» Dann F10 drücken und prüfen.
5. Alle machen es einmal selbst.
6. **Gleich jetzt:** Alle stellen in VS Code die Einstellung «Python › Analysis: Type Checking Mode» auf `basic` (Ctrl + `,`, nach «type checking» suchen). Wird in Lektion 4 gebraucht.

### 30–45 Übungen (ohne KI)

Fertige `02_funktionen.py` freigeben, Aufgaben stehen unten in der Datei. Aufgaben 1 und 2 sind für alle, Aufgabe 3 für die Schnellen, Zusatzaufgaben 4 bis 6 für sehr Schnelle.

Lösung Aufgabe 1: `format_duration(3725)` ergibt `1:02:05`.

Rundgang: Wer feststeckt, bekommt den Hinweis «Setz einen Breakpoint und schau, was in den Variablen steht.»

## Pause

## Lektion 3: Listen und Dictionaries

### 0–10 Vorhersagen (KI-frei)

1. `03_mediathek_start.py` freigeben. Alle öffnen die Datei. **Sagen:** «Das ist unsere Mediathek: eine Liste von Dateien. Jede Datei ist ein Dictionary, darin eine Liste von Spuren, jede Spur wieder ein Dictionary. Das ist genau so aufgebaut wie die Ausgabe von `ffprobe`, nur kürzer.»
2. Zwei Fragen an die Wandtafel, zu zweit beantworten:
   - `library[1]["streams"][2]["codec_name"]` **Erwartet:** `"ass"` (zweite Datei Sintel, dritte Spur)
   - `library[2]["streams"][3]["language"]` **Erwartet:** `KeyError`, weil die Untertitelspur von Tears of Steel keine Sprache hat
3. **Sagen:** «Zählen beginnt bei 0. Und echte Daten sind nie vollständig.»

### 10–30 Live-Coding (alle schreiben unter den Daten mit)

**Schritt 1: Alle Dateien ausgeben.**

```python
for media_file in library:
    print(media_file["file_name"])
```

**Schritt 2: Auflösung, zuerst naiv.**

```python
for media_file in library:
    video = media_file["streams"][0]
    print(media_file["file_name"], video["width"], video["height"])
```

**Fragen:** «Ist die Videospur immer die erste?» **Erwartet:** Hier zufällig ja, garantiert ist es nicht. Also schreiben wir eine Funktion, die die Spuren nach Typ heraussucht.

**Schritt 3: `streams_of_type`, zuerst mit Schleife.**

```python
def streams_of_type(media_file, codec_type):
    result = []
    for stream in media_file["streams"]:
        if stream["codec_type"] == codec_type:
            result.append(stream)
    return result
```

Dann dieselbe Funktion als List Comprehension zeigen. **Sagen:** «Das ist dasselbe, nur kürzer. Die KI schreibt oft diese Form, deshalb müsst ihr sie lesen können.»

```python
def streams_of_type(media_file, codec_type):
    return [stream for stream in media_file["streams"] if stream["codec_type"] == codec_type]
```

Schleife von Schritt 2 anpassen und die Audiosprachen ergänzen:

```python
for media_file in library:
    video = streams_of_type(media_file, "video")[0]
    audio_languages = [stream["language"] for stream in streams_of_type(media_file, "audio")]
    print(f"{media_file['file_name']}: {video['width']}x{video['height']}, Audio: {', '.join(audio_languages)}")
```

**Schritt 4: Codecs zählen.** **Fragen:** «Wie zählt ihr, wie oft jeder Codec vorkommt?» Kurz Ideen sammeln, dann **Tippen** (bewusst mit Fehler):

```python
counts = {}
for media_file in library:
    for stream in media_file["streams"]:
        counts[stream["codec_name"]] += 1
print(counts)
```

Ausführen: `KeyError: 'h264'`. **Fragen:** «Warum?» **Erwartet:** Beim ersten Mal gibt es den Schlüssel noch nicht. Korrigieren:

```python
        codec_name = stream["codec_name"]
        counts[codec_name] = counts.get(codec_name, 0) + 1
```

**Sagen:** «`.get()` gibt den Vorgabewert zurück, wenn der Schlüssel fehlt.»

**Schritt 5: Alle Sprachen als Set.** Bewusst mit `stream["language"]` beginnen, das gibt wieder einen `KeyError` (der Fall aus der Vorhersage). Korrigieren mit `stream.get("language", "unbekannt")`.

```python
all_languages = set()
for media_file in library:
    for stream in media_file["streams"]:
        all_languages.add(stream.get("language", "unbekannt"))
print(all_languages)
```

**Sagen:** «Ein Set enthält jeden Wert nur einmal. Die Reihenfolge ist nicht festgelegt.» Wenn die Zeit knapp ist, Schritt 5 nur in der fertigen Datei zeigen.

### 30–45 Üben (ohne KI)

Fertige `03_mediathek.py` freigeben. Aufgaben 2 und 3 für alle, Aufgabe 4 für die Schnellen, Zusatzaufgaben 5 bis 8 für sehr Schnelle.

Lösungsskizzen:

```python
# Aufgabe 2: Gesamtdauer in Minuten
total_seconds = sum(media_file["duration_seconds"] for media_file in library)
print(total_seconds / 60)  # 36.966..., also rund 37 Minuten

# Aufgabe 3: Dateien mit deutschem Untertitel (nur Sintel)
for media_file in library:
    for stream in streams_of_type(media_file, "subtitle"):
        if stream.get("language") == "deu":
            print(media_file["file_name"])
```

Aufgabe 4 ergibt Sintel und Tears of Steel (je 6 Kanäle).

Wenn alle schnell fertig sind: Zusatzaufgabe 6 (Codec → Liste von Dateien) gemeinsam besprechen. **Fragen:** «Welche Datenstruktur nehmt ihr, und warum?»

## Lektion 4: Dataclasses und Type Hints, bauen mit KI

### 0–15 Input

1. `03_mediathek.py` und `04_dataclasses.py` nebeneinander öffnen (Rechtsklick auf den Tab, «Split Right»).
2. **Sagen:** «Dieselben Daten, aber jetzt sagen wir Python, wie eine Spur und eine Datei aussehen.»
3. Zeigen und erklären:
   - `@dataclass` und die Felder mit Typ: `codec_name: str`
   - `language: str | None = None` heisst: Text oder nichts, Vorgabe ist nichts
   - `streams: list[Stream]` heisst: eine Liste von Spuren
   - Funktion mit Type Hints: `def streams_of_type(media_file: MediaFile, codec_type: str) -> list[Stream]:`
4. Live in `04_dataclasses.py` am Ende `library[0].` tippen: VS Code schlägt die Felder vor. Im Dictionary geht das nicht.
5. Die zwei auskommentierten Zeilen am Ende einkommentieren:
   - `print(library[0].file_nme)` wird rot unterstrichen, **bevor** das Programm läuft.
   - `MediaFile("Test.mkv", "596", [])` wird rot unterstrichen: Text statt Zahl.
6. Zum Vergleich in `03_mediathek.py` `print(library[0]["file_nme"])` tippen: kein Hinweis. Erst beim Ausführen kommt der `KeyError`.
7. **Sagen:** «Type Hints ändern nichts daran, wie das Programm läuft. Sie helfen euch und der KI, Fehler früher zu sehen. KI-Code mit Type Hints lässt sich viel leichter prüfen.»

Falls nichts unterstrichen wird: Die Einstellung `basic` fehlt (siehe Lektion 2).

### 15–40 Bauen mit KI

1. **Sagen:** «Wir bauen einen Gesundheitsbericht für die Mediathek. Bevor ihr die KI fragt, schreibt ihr in 5 Minuten auf Papier auf, was rauskommen soll.»
2. Leitfragen an die Wandtafel:
   - Was wird pro Datei ausgegeben?
   - Welche Gründe für das Umwandeln gibt es?
   - Wie sieht eine Datei aus, die «in Ordnung» ist?
3. Dann mit KI bauen, ausgehend von `04_dataclasses.py`. **Regel:** Nur übernehmen, was man erklären kann.
4. Rundgang. Gute Fragen beim Vorbeigehen: «Was macht diese Zeile? Was passiert, wenn eine Datei keine Audiospur hat? Stimmt die Ausgabe mit deinem Zettel überein?»

### 40–45 Kurzer Check

Zwei Personen zeigen ihre Ausgabe am Beamer. **Fragen** an die Klasse: «Stimmt die Ausgabe mit der Spezifikation überein?»

## Pause

## Lektion 5: Fehlersuche und Abschluss

### 0–25 Fehlersuche in `05_fehlersuche.py` (KI-frei)

1. **Sagen:** «Diesen Bericht hat eine KI geschrieben. Oben in der Datei steht, was rauskommen müsste. Es hat drei Fehler drin. Findet sie, ohne KI.»
2. Zu zweit arbeiten lassen. Nach 10 Minuten Zwischenstand: Wer hat wie viele?
3. Hinweise, falls es harzt:
   - Nach Fehler 1: «Vergleicht die Ausgabe Zeile für Zeile mit der erwarteten Ausgabe.»
   - «Setzt einen Breakpoint in `find_problems` und schaut bei Big Buck Bunny, was `stream["bit_rate"]` ist.»
   - «Was macht `return` mitten in der Schleife?»
4. Gemeinsam auflösen:

| Fehler | Symptom | Ursache | Korrektur |
|---|---|---|---|
| 1 | Absturz `KeyError: 'language'` | Die ASS-Spur von Sintel hat keine Sprache | `stream.get('language', 'unbekannt')` |
| 2 | Big Buck Bunny: «Bitrate zu hoch» bei 8 Mbit/s | Text mit Text verglichen: `"8000000" > "20000000"`, weil `"8" > "2"` | `MAXIMUM_BIT_RATE = 20_000_000` und `int(stream["bit_rate"]) > MAXIMUM_BIT_RATE` |
| 3 | Tears of Steel: ASS-Untertitel fehlt | `return problems` nach DTS beendet die Funktion zu früh | Zeile löschen |

5. **Sagen:** «Fehler 2 ist typisch für KI: Sie hat einen `TypeError` ‹behoben›, indem sie die Grenze auch zu Text gemacht hat. Das läuft und sieht vernünftig aus, ist aber falsch. Erinnert ihr euch an Lektion 1? Was aus einer Datei kommt, ist Text.»

### 25–35 Walkthroughs

Zwei bis drei Personen erklären ihren Gesundheitsbericht aus Lektion 4, je eine Minute, Zeile für Zeile. Freiwillige zuerst, sonst gezielt fragen.

Fragen an die Erklärenden (eine reicht):
- «Was passiert, wenn eine Datei keine Videospur hat?»
- «Hätte deine KI-Version dieselben Fehler gemacht wie `05_fehlersuche.py`?»
- «Warum hat die KI hier eine Liste und nicht ein Dictionary genommen?»

**Sagen:** «Genau so läuft die mündliche Prüfung am 12. Januar: Ihr erklärt eigenen Code.»

### 35–45 Abschluss

1. Lernziele nochmals zeigen. **Fragen:** «Welches Ziel sitzt, welches noch nicht?» (Daumen hoch, seitwärts, runter)
2. Ausblick: Samstag, 12. Dezember, Git. Am 19. Dezember lesen wir echte Daten aus Dateien und JSON ein.
3. Keine Pflichtaufgabe. Wer will, löst die Zusatzaufgaben.

## Wenn es schneller geht

- Lektion 2: Zusatzaufgabe 5 (Abfrage mit `while` und `input()`) für alle. Bei Eingabe «zehn» stürzt das Programm ab, zurück zu Lektion 1.
- Lektion 3: Zusatzaufgabe 6 gemeinsam besprechen.
- Ganzer Abend: Lektion 4 früher beginnen, den Gesundheitsbericht zusätzlich als Markdown-Tabelle ausgeben lassen.

## Wenn es langsamer geht

- Lektion 2 und 3: den letzten Schritt des Live-Codings nur in der fertigen Datei zeigen.
- Lektion 4: die KI-Bauphase auf 15 Minuten kürzen.
- Lektion 5: nur zwei Walkthroughs.
