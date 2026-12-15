import os
import subprocess

from colors import Colors

def extract_metadata(media_file_path: str, metadata_folder_path: str):
    """Extract metadata from a media file using ffprobe and save it as a JSON file."""

    file_name = os.path.basename(media_file_path)
    directory = os.path.abspath(os.path.dirname(media_file_path))
    output_path = os.path.join(metadata_folder_path, file_name + ".json")

    try:
        subprocess.run(
            ['ffprobe', '-v', 'quiet', '-show_format', '-show_streams', '-print_format', 'json', '-o', output_path, file_name],
            cwd=directory,
            check=True) 
    except FileNotFoundError:
        print(f"{Colors.RED}ffprobe not found. It needs to be in PATH.{Colors.END}")
