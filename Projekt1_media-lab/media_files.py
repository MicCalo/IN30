import os
from colors import Colors

def _scan_dir(dir: str, files: list[str]):
    """ Recursively scan a directory for media files and add them to the list."""

    for entry in os.listdir(dir):
        path = os.path.join(dir, entry)
        if os.path.isdir(path):
            _scan_dir(path, files)
        else:
            extension = entry.split('.')[-1]
            if extension in ('mp4', 'mkv', 'avi', 'mov'):
                files.append(path)


def get_media_files(start_path: str) -> list[str]:
    """Get a list of media files in the 'media' folder."""

    media_files = []
    media_folder = os.path.join(start_path, 'media')
    if os.path.exists(media_folder):        
        _scan_dir(media_folder, media_files)
    else:
        print(f"{Colors.RED}Media folder not found!{Colors.END}")
    return media_files