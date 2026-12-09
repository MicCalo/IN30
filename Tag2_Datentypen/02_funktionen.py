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
#
# Zusatzaufgaben (für die Schnellen):
# 4. Schreibe format_file_size(size_in_bytes), die z. B. "850 MB" oder "1.4 GB"
#    zurückgibt. Tipp: if/elif und f"{value:.1f}".
# 5. Baue mit while und input() eine kleine Abfrage: Codec, Bit-Tiefe und
#    Audio-Codec eingeben, Antwort ausgeben, bis jemand "ende" eingibt.
#    Was passiert, wenn bei der Bit-Tiefe "zehn" eingegeben wird?
# 6. Lass die KI needs_transcoding anders schreiben (z. B. in einer Zeile).
#    Welche Version ist leichter zu lesen? Liefern beide immer dasselbe?
