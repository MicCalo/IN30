# Termin 3, Lektion 1: Aufwärmen (KI-frei)
# Zuerst NICHT ausführen. Zu zweit für jede print-Zeile die Ausgabe auf Papier vorhersagen.

from dataclasses import dataclass


@dataclass
class Stream:
    codec_type: str
    codec_name: str
    bit_depth: int = 0


video = Stream("video", "hevc", 10)
audio = Stream("audio", "ac3")
streams = [video, audio, Stream("audio", "aac")]

# 1. Dataclasses
print(video.codec_name, audio.bit_depth)
print(audio == Stream("audio", "ac3"))
print(len(streams), streams[-1].codec_name)

# 2. List Comprehension: neu für heute
all_streams = [stream.codec_name for stream in streams]
audio_streams = [stream.codec_name for stream in streams if stream.codec_type == "audio"]
print(audio_streams)

# 3. Sets: neu für heute
television_audio = {"aac", "ac3", "aac"}
print(len(television_audio))
print("dts" in television_audio)
browser_audio = {"aac", "opus", "flac"}
print(television_audio & browser_audio)  # was beide können
print(television_audio - browser_audio)  # was nur der Fernseher kann

# 4. Und das hier?
video.bit_depth = 8
print(streams[0].bit_depth)
