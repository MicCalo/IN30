# Media-Lab: Gesundheitsbericht der Mediathek
# Startpunkt für Termin 3 (12. Dezember).
# Die Daten beschreiben die vier Testfilme in media/movies.
# Am 19. Dezember lesen wir sie mit ffprobe direkt aus den Dateien.

from catalogue import library, clients
from models import MediaFile, ClientProfile, Stream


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

def transcoding_reasons_static(media_file: MediaFile) -> list[str]:
    reasons = []
    for stream in media_file.streams:
        if stream.codec_type == "video" and stream.codec_name != "h264":
            reasons.append(f"Video-Codec {stream.codec_name}")
        if stream.codec_type == "video" and stream.bit_depth > 8:
            reasons.append(f"Farbtiefe {stream.bit_depth} Bit")
        if stream.codec_type == "audio" and stream.codec_name in ("dts", "truehd"):
            reasons.append(f"Audio-Codec {stream.codec_name}")
        if stream.codec_type == "subtitle" and stream.codec_name == "ass":
            reasons.append("ASS-Untertitel einbrennen")
    return reasons

def transcoding_reasons(media_file: MediaFile, client: ClientProfile) -> list[str]:
    reasons = []
    for stream in media_file.streams:
        if stream.codec_type == "video":
            if stream.codec_name not in client.video_codecs:
                reasons.append(f"Video-Codec {stream.codec_name}")
            if stream.bit_depth > client.maximum_bit_depth:
                reasons.append(f"Farbtiefe {stream.bit_depth} Bit")
        elif stream.codec_type == "audio":
            if stream.codec_name not in client.audio_codecs:
                reasons.append(f"Audio-Codec {stream.codec_name}")
        elif stream.codec_type == "subtitle":
            if stream.codec_name not in client.subtitle_codecs:
                reasons.append(f"Untertitel {stream.codec_name} einbrennen")
    return reasons


def print_report(client: ClientProfile) -> None:
    print(f"Gesundheitsbericht für: {client.name}")
    for media_file in library:
        reasons = transcoding_reasons(media_file, client)
        if reasons:
            print(f"  UMWANDELN  {media_file.file_name}: {', '.join(reasons)}")
        else:
            print(f"  OK         {media_file.file_name}")
    print()

for media_file in library:
    print(media_file.file_name, needs_transcoding(media_file))

for media_file in library:
    reasons = transcoding_reasons_static(media_file)
    if reasons:
        print(f"UMWANDELN  {media_file.file_name}: {', '.join(reasons)}")
    else:
        print(f"OK         {media_file.file_name}")

for client in clients:
    print_report(client)
