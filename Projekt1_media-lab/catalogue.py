# Die Daten des Media-Labs. Am 19. Dezember ersetzen wir library durch ffprobe.
from models import ClientProfile, MediaFile, Stream

library = [
    MediaFile("Direct Play H264 AAC (2026).mp4", 20, [
        Stream("video", "h264", bit_depth=8),
        Stream("audio", "aac", language="eng", channels=2),
    ]),
    MediaFile("HEVC 10bit AC3 Surround (2026).mkv", 20, [
        Stream("video", "hevc", bit_depth=10),
        Stream("audio", "ac3", language="eng", channels=6),
    ]),
    MediaFile("H264 DTS Audio (2026).mkv", 20, [
        Stream("video", "h264", bit_depth=8),
        Stream("audio", "dts", language="eng", channels=2),
    ]),
    MediaFile("H264 ASS Subtitles (2026).mkv", 20, [
        Stream("video", "h264", bit_depth=8),
        Stream("audio", "aac", language="eng", channels=2),
        Stream("subtitle", "ass", language="deu"),
    ]),
]

clients = [
    ClientProfile(
        name="Alter Fernseher",
        video_codecs={"h264"},
        audio_codecs={"aac", "ac3"},
        subtitle_codecs={"subrip"},
    ),
    # In Lektion 8 so angepasst, dass es zu dem passt, was Jellyfin im eigenen Browser macht.
    # Beispiel für Chrome ohne HEVC-Unterstützung:
    ClientProfile(
        name="Browser",
        video_codecs={"h264"},
        audio_codecs={"aac"},
        subtitle_codecs={"subrip", "ass"},
    ),
]
