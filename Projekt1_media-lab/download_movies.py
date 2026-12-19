import os
import urllib.request
import zipfile
from colors import Colors

def _download_movie(movie_url: str, meadia_folder: str):
    """Download a movie and save it to the specified movie folder."""

    movie_name = movie_url.split('/')[-1]
    movie_name_without_extension = movie_name.split('.')[0] # dont use splitext: some movies are zipped (e.g TheMove.mp4.zip) and we want only the first part ('TheMovie')
    target_folder = os.path.join(meadia_folder, 'movies', movie_name_without_extension)
    os.makedirs(target_folder, exist_ok=True)
    target_file_path = os.path.join(target_folder, movie_name)

    if not os.path.exists(target_file_path):
        print(f"Downloading {Colors.BOLD}{movie_name}{Colors.END} from '{movie_url}'")

        urllib.request.urlretrieve(movie_url, target_file_path)
        print(f"  ✅ downloaded")
        #bonus: if the downloaded file is a zip file, extract it to the target folder
        if movie_name.split('.')[-1] == 'zip':           
            with zipfile.ZipFile(target_file_path, 'r') as zip_ref:
                zip_ref.extractall(target_folder)
                        
            print(f"  ✅ extracted")        
    else:
        print(f"{Colors.BOLD}{movie_name}{Colors.END} already exists, skipping download.")

    

def download_movies(meadia_folder: str, download_list_filename: str):
    # read the list of movies from the text file (/docs/downloads.txt) and download them

    if not os.path.exists(download_list_filename):
       raise FileNotFoundError(f"Download list file not found: {download_list_filename}")
    
    with open(download_list_filename, 'r') as f:
        for line in f:
            striped = line.strip()
            if striped and not striped.startswith('#'):

                _download_movie(striped, meadia_folder)
    
if __name__ == "__main__":
    script_path = os.path.abspath(os.path.dirname(__file__))
   

    download_list_filename = os.path.join(script_path, 'doc', 'downloads.txt')
    movie_folder = os.path.join(script_path, 'media')
    
    download_movies(movie_folder, download_list_filename)