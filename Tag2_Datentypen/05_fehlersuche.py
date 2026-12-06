# Termin 2, Lektion 5: Fehlersuche
# Diesen Gesundheitsbericht hat eine KI geschrieben. Er enthält drei Fehler.
#
# Erwartete Ausgabe:
#   Big Buck Bunny (2008).mp4: in Ordnung
#   Sintel (2010).mkv: Video-Codec hevc, Bitrate zu hoch, ASS-Untertitel (unbekannt)
#   Tears of Steel (2012).mkv: DTS-Audio, ASS-Untertitel (deu)

MAXIMUM_BIT_RATE = "20000000"  # 20 Mbit/s, als Text wie bei ffprobe

library = [
    {
        "file_name": "Big Buck Bunny (2008).mp4",
        "streams": [
            {"codec_type": "video", "codec_name": "h264", "bit_rate": "8000000"},
            {"codec_type": "audio", "codec_name": "aac", "language": "eng"},
        ],
    },
    {
        "file_name": "Sintel (2010).mkv",
        "streams": [
            {"codec_type": "video", "codec_name": "hevc", "bit_rate": "45000000"},
            {"codec_type": "audio", "codec_name": "ac3", "language": "eng"},
            {"codec_type": "subtitle", "codec_name": "ass"},
        ],
    },
    {
        "file_name": "Tears of Steel (2012).mkv",
        "streams": [
            {"codec_type": "video", "codec_name": "h264", "bit_rate": "12000000"},
            {"codec_type": "audio", "codec_name": "dts", "language": "eng"},
            {"codec_type": "subtitle", "codec_name": "ass", "language": "deu"},
        ],
    },
]


def find_problems(media_file):
    problems = []
    for stream in media_file["streams"]:
        if stream["codec_type"] == "video":
            if stream["codec_name"] != "h264":
                problems.append(f"Video-Codec {stream['codec_name']}")
            if stream["bit_rate"] > MAXIMUM_BIT_RATE:
                problems.append("Bitrate zu hoch")
        if stream["codec_type"] == "audio":
            if stream["codec_name"] == "dts":
                problems.append("DTS-Audio")
                return problems
        if stream["codec_type"] == "subtitle":
            if stream["codec_name"] == "ass":
                problems.append(f"ASS-Untertitel ({stream['language']})")
    return problems


for media_file in library:
    problems = find_problems(media_file)
    if problems:
        print(f"{media_file['file_name']}: {', '.join(problems)}")
    else:
        print(f"{media_file['file_name']}: in Ordnung")
