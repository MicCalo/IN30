# Erzeugt die vier synthetischen Testfilme für das Media-Lab.
# Braucht ffmpeg im PATH. Im Ordner media-lab ausführen:
#   python generate_test_media.py
# Nur für dich als Lehrperson: Die Teilnehmenden bekommen die fertigen Dateien.
import subprocess
from pathlib import Path

MEDIA_ROOT = Path(__file__).parent.parent / "media"
DURATION_SECONDS = 20
VIDEO_SOURCE = "testsrc2=size=1280x720:rate=25"
AUDIO_SOURCE = "sine=frequency=440:sample_rate=48000"

SUBTITLE_TEXT = """[Script Info]
ScriptType: v4.00+

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, Bold, Alignment, MarginV
Style: Default,Arial,48,&H0000FFFF,1,2,40

[Events]
Format: Layer, Start, End, Style, Text
Dialogue: 0,0:00:01.00,0:00:05.00,Default,Gelber ASS-Untertitel
Dialogue: 0,0:00:06.00,0:00:10.00,Default,Muss der Server ihn einbrennen?
"""

# Filmname -> (Dateiendung, ffmpeg-Argumente für die Codecs, mit Untertitel)
MOVIES = {
    "Direct Play H264 AAC (2026)": (
        ".mp4",
        ["-c:v", "libx264", "-preset", "veryfast", "-crf", "32", "-c:a", "aac", "-ac", "2"],
        False,
    ),
    "HEVC 10bit AC3 Surround (2026)": (
        ".mkv",
        ["-c:v", "libx265", "-preset", "veryfast", "-crf", "32", "-pix_fmt", "yuv420p10le",
         "-x265-params", "log-level=error",
         "-c:a", "ac3", "-ac", "6"],
        False,
    ),
    "H264 DTS Audio (2026)": (
        ".mkv",
        ["-c:v", "libx264", "-preset", "veryfast", "-crf", "32", "-c:a", "dca", "-ac", "2", "-strict", "-2"],
        False,
    ),
    "H264 ASS Subtitles (2026)": (
        ".mkv",
        ["-c:v", "libx264", "-preset", "veryfast", "-crf", "32", "-c:a", "aac", "-ac", "2", "-c:s", "ass"],
        True,
    ),
}


def run_ffmpeg(arguments):
    subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *arguments],
        check=True,
    )


def generate_movie(name, extension, codec_arguments, with_subtitles):
    movie_folder = MEDIA_ROOT / "movies" / name
    movie_folder.mkdir(parents=True, exist_ok=True)

    inputs = ["-f", "lavfi", "-i", VIDEO_SOURCE, "-f", "lavfi", "-i", AUDIO_SOURCE]
    stream_mapping = ["-map", "0:v", "-map", "1:a"]
    if with_subtitles:
        subtitle_path = movie_folder / "subtitles.ass"
        subtitle_path.write_text(SUBTITLE_TEXT, encoding="utf-8")
        inputs += ["-i", str(subtitle_path)]
        stream_mapping += ["-map", "2:s", "-metadata:s:s:0", "language=deu"]

    output_path = movie_folder / f"{name}{extension}"
    run_ffmpeg([
        *inputs, *stream_mapping,
        "-metadata:s:a:0", "language=eng",
        "-t", str(DURATION_SECONDS),
        *codec_arguments,
        str(output_path),
    ])

    if with_subtitles:
        subtitle_path.unlink()


def main():
    for name, (extension, codec_arguments, with_subtitles) in MOVIES.items():
        print(f"Film: {name}")
        generate_movie(name, extension, codec_arguments, with_subtitles)


if __name__ == "__main__":
    main()
