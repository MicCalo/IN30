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


# Fragen ohne KI:
print(library[1]["streams"][2]["codec_name"])
print(library[2]["streams"][3]["language"])


# Ab hier schreiben wir den Code gemeinsam.
