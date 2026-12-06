# Termin 2, Lektion 4: Dataclasses und Type Hints
# Dieselbe Mediathek wie in 03_mediathek.py, aber mit eigenen Datentypen.
# Vorteil: VS Code kennt die Felder, ergänzt sie und meldet Tippfehler.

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
    MediaFile("Big Buck Bunny (2008).mp4", 596, [
        Stream("video", "h264", bit_depth=8),
        Stream("audio", "aac", language="eng", channels=2),
    ]),
    MediaFile("Sintel (2010).mkv", 888, [
        Stream("video", "hevc", bit_depth=10),
        Stream("audio", "ac3", language="eng", channels=6),
        Stream("subtitle", "ass", language="deu"),
        Stream("subtitle", "subrip", language="eng"),
    ]),
    MediaFile("Tears of Steel (2012).mkv", 734, [
        Stream("video", "h264", bit_depth=8),
        Stream("audio", "dts", language="eng", channels=6),
        Stream("audio", "aac", language="deu", channels=2),
        Stream("subtitle", "subrip"),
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

print(library[0].streams[1])

# Ausprobieren: Zeile einkommentieren und schauen, was VS Code meldet,
# bevor das Programm läuft. Danach dasselbe mit einem Dictionary in 03_mediathek.py:
# print(library[0].file_nme)
# MediaFile("Test.mkv", "596", [])
