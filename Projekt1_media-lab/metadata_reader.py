import json

from models import MediaFile, Stream


def read_bit_depth(stream_data: dict) -> int:
    """Bit depth of a video stream, read from the pixel format (yuv420p = 8, yuv420p10le = 10)."""

    if stream_data["codec_type"] != "video":
        return 0
    if "p10" in stream_data.get("pix_fmt", ""):
        return 10
    return 8


def read_stream(stream_data: dict) -> Stream:
    """Create a Stream from one entry of the 'streams' list of ffprobe."""

    return Stream(
        codec_type=stream_data["codec_type"],
        codec_name=stream_data.get("codec_name", ""),
        language=stream_data.get("tags", {}).get("language"),
        channels=stream_data.get("channels", 0),
        bit_depth=read_bit_depth(stream_data),
    )


def read_media_file(json_file_path: str) -> MediaFile:
    """Create a MediaFile from a JSON file written by ffprobe."""

    with open(json_file_path, encoding="utf-8") as json_file:
        metadata = json.load(json_file)

    streams = [read_stream(stream_data) for stream_data in metadata["streams"]]
    return MediaFile(
        file_name=metadata["format"]["filename"],
        duration_seconds=round(float(metadata["format"]["duration"])),
        streams=streams,
    )