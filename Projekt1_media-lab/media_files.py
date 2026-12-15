import os

def _find_media_folder(start_path: str) -> str:
    """Find the media folder by looking for a 'media' subfolder."""
    
    current_path = start_path
    while True:
        media_path = os.path.join(current_path, "media")
        if os.path.isdir(media_path):
            return media_path
        parent_path = os.path.dirname(current_path)
        if parent_path == current_path:
            raise FileNotFoundError("Could not find 'media' folder.")
        current_path = parent_path


def _scan_dir(dir: str, files: list[str]):
    for entry in os.listdir(dir):
        path = os.path.join(dir, entry)
        if os.path.isdir(path):
            _scan_dir(path, files)
        else:
            ext = entry.split('.')[-1]
            if ext in ('mp4', 'mkv', 'avi', 'mov'):
                files.append(path)


def get_media_files(start_path: str) -> list[str]:
    """Get a list of media files in the 'media' folder."""

    media_folder = _find_media_folder(start_path)
    media_files = []
    _scan_dir(media_folder, media_files)
    return media_files