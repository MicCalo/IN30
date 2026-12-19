# Media-Lab: Gesundheitsbericht der Mediathek


import os
from colors import Colors
from catalogue import clients
from models import MediaFile, ClientProfile
from media_files import get_media_files
from extract_metadata import extract_metadata
from metadata_reader import read_media_file
from download_movies import download_movies

def transcoding_reasons(media_file: MediaFile, client: ClientProfile) -> list[str]:
    """Determine the reasons why a media file would need to be transcoded for a given client profile. Empty list if no transcoding is needed"""
    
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


def print_report(client: ClientProfile, library: list[MediaFile]) -> None:
    """Print a health report for a given client profile."""

    print(f"Gesundheitsbericht für: {client.name}")
    for media_file in library:
        reasons = transcoding_reasons(media_file, client)
        if reasons:
            print(f"  {Colors.BG_RED}UMWANDELN{Colors.END}  {Colors.BOLD}{media_file.file_name}{Colors.END}: {', '.join(reasons)}")
        else:
            print(f"  {Colors.BG_GREEN}OK{Colors.END}         {Colors.BOLD}{media_file.file_name}{Colors.END}")
    print()

media_folder = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'media')
metadata_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'meta-data')
os.makedirs(metadata_path, exist_ok=True)

try:
    # This is intentionally _NOT_ done in the docker container: The list of movies to download ('doc/downloads.txt') is not in the container. And  media folder is read-only for the container.
    download_movies(media_folder, os.path.join(os.path.abspath(os.path.dirname(__file__)), 'doc', 'downloads.txt'))    
except FileNotFoundError as e:
    print(f"{Colors.YELLOW}Warning - can't download movies: {e}{Colors.END}")

files = get_media_files(media_folder)

library = []
print(f"{len(files)} Medien-Dateien gefunden:")
for media_file_path in files:
    json_path = extract_metadata(media_file_path, metadata_path)
    media_file = read_media_file(json_path)
    library.append(media_file)


for client in clients:
    print_report(client, library)
 