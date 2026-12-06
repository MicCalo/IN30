# Termin 2, Lektion 2: Kontrollstrukturen und Funktionen
# Muss ein Film für das Abspielen umgewandelt (transkodiert) werden?


def format_duration(total_seconds):
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    return f"{hours}:{minutes:02d}:{seconds:02d}"


def needs_transcoding(video_codec, bit_depth, audio_codec):
    # Grobe Regel: Was spielen Browser und die meisten Fernseher direkt ab?
    if video_codec != "h264":
        return True
    if bit_depth > 8:
        return True
    if audio_codec in ("dts", "truehd"):
        return True
    return False


print("Big Buck Bunny", format_duration(596), needs_transcoding("h264", 8, "aac"))
print("Sintel", format_duration(888), needs_transcoding("hevc", 10, "ac3"))
print("Tears of Steel", format_duration(734), needs_transcoding("h264", 8, "dts"))

# Aufgaben (ohne KI):
# 1. Was gibt format_duration(3725) zurück? Erst vorhersagen, dann prüfen.
# 2. Neue Regel: Videos, die breiter als 1920 Pixel sind, müssen auch
#    transkodiert werden. Ergänze einen Parameter width.
# 3. Schreibe transcoding_reason(video_codec, bit_depth, audio_codec), die den
#    Grund als Text zurückgibt (z. B. "Video-Codec hevc") oder None, wenn der
#    Film direkt abgespielt werden kann.
