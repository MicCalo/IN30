# Media-Lab: Gesundheitsbericht der Mediathek
# Startpunkt für Termin 3 (12. Dezember).
# Die Daten beschreiben die vier Testfilme in media/movies.
# Am 19. Dezember lesen wir sie mit ffprobe direkt aus den Dateien.

from dataclasses import dataclass


@dataclass
class Stream:
    codec_type: str  # "video", "audio" oder "subtitle"
    codec_name: str
    language: str | None = None
    channels: int = 0
    bit_depth: int = 0


@dataclass
class MediaFile:
    file_name: str
    duration_seconds: int
    streams: list[Stream]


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


def streams_of_type(media_file: MediaFile, codec_type: str) -> list[Stream]:
    return [stream for stream in media_file.streams if stream.codec_type == codec_type]


def needs_transcoding(media_file: MediaFile) -> bool:
    for stream in streams_of_type(media_file, "video"):
        if stream.codec_name != "h264" or stream.bit_depth > 8:
            return True
    for stream in streams_of_type(media_file, "audio"):
        if stream.codec_name in ("dts", "truehd"):
            return True
    return False


for media_file in library:
    print(media_file.file_name, needs_transcoding(media_file))
