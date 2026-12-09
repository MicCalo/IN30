# Termin 2, Lektion 3: Listen und Dictionaries
# Eine kleine Mediathek, vereinfacht nach der Ausgabe von ffprobe:
# Jede Datei hat mehrere Spuren (streams): Video, Audio, Untertitel.

library = [
    {
        "file_name": "Big Buck Bunny (2008).mp4",
        "duration_seconds": 596,
        "streams": [
            {"codec_type": "video", "codec_name": "h264", "width": 1920, "height": 1080, "bit_depth": 8},
            {"codec_type": "audio", "codec_name": "aac", "channels": 2, "language": "eng"},
        ],
    },
    {
        "file_name": "Sintel (2010).mkv",
        "duration_seconds": 888,
        "streams": [
            {"codec_type": "video", "codec_name": "hevc", "width": 3840, "height": 2160, "bit_depth": 10},
            {"codec_type": "audio", "codec_name": "ac3", "channels": 6, "language": "eng"},
            {"codec_type": "subtitle", "codec_name": "ass", "language": "deu"},
            {"codec_type": "subtitle", "codec_name": "subrip", "language": "eng"},
        ],
    },
    {
        "file_name": "Tears of Steel (2012).mkv",
        "duration_seconds": 734,
        "streams": [
            {"codec_type": "video", "codec_name": "h264", "width": 1920, "height": 800, "bit_depth": 8},
            {"codec_type": "audio", "codec_name": "dts", "channels": 6, "language": "eng"},
            {"codec_type": "audio", "codec_name": "aac", "channels": 2, "language": "deu"},
            {"codec_type": "subtitle", "codec_name": "subrip"},
        ],
    },
]


def streams_of_type(media_file, codec_type):
    return [stream for stream in media_file["streams"] if stream["codec_type"] == codec_type]


def count_codecs(library):
    counts = {}
    for media_file in library:
        for stream in media_file["streams"]:
            codec_name = stream["codec_name"]
            counts[codec_name] = counts.get(codec_name, 0) + 1
    return counts


for media_file in library:
    video = streams_of_type(media_file, "video")[0]
    audio_languages = [stream["language"] for stream in streams_of_type(media_file, "audio")]
    print(f"{media_file['file_name']}: {video['width']}x{video['height']}, Audio: {', '.join(audio_languages)}")

print(count_codecs(library))

all_languages = set()
for media_file in library:
    for stream in media_file["streams"]:
        all_languages.add(stream.get("language", "unbekannt"))
print(all_languages)

# Aufgaben:
# 1. Vorhersagen: Was ergibt library[1]["streams"][2]["codec_name"]?
#    Und library[2]["streams"][3]["language"]?
# 2. Berechne die Gesamtdauer der Mediathek in Minuten.
# 3. Gib alle Dateien aus, die einen deutschen Untertitel haben.
# 4. Gib alle Dateien aus, die eine Audiospur mit mehr als 2 Kanälen haben.
#
# Zusatzaufgaben (für die Schnellen):
# 5. Sortiere die Mediathek nach Dauer und gib die Titel aus.
#    Tipp: sorted() mit key=
# 6. Baue ein Dictionary, das zu jedem Codec die Liste der Dateien enthält:
#    {"h264": ["Big Buck Bunny (2008).mp4", "Tears of Steel (2012).mkv"], ...}
# 7. Speichere die Auflösung als Tupel (width, height). Was ergibt
#    (1920, 1080) > (1920, 800)? Und (1280, 720) > (1920, 800)? Warum?
# 8. Lass die KI Aufgabe 6 lösen und vergleiche mit deiner Lösung.
