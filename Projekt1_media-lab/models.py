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


@dataclass
class ClientProfile:
    name: str
    video_codecs: set[str]
    audio_codecs: set[str]
    subtitle_codecs: set[str]
    maximum_bit_depth: int = 8
