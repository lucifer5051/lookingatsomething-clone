import os
import urllib.request
import urllib.error

base_url = "https://www.lookingatsomething.com/"

files = [
    "index.html",
    "html/index.html",
    "html/libs/easeljs-0.6.0.min.js",
    "html/libs/tweenjs-0.3.0.min.js",
    "html/libs/movieclip-0.6.0.min.js",
    "html/rf/media/SoundController.js",
    "html/rf/util/RandomUtil.js",
    "html/rf/device/Device.js",
    "html/libs/buzz.js",
    "html/js/exported.js",
    "html/js/Config.js",
    "html/js/Weather.js",
    "html/main.js"
]

def download_file(url_path):
    url = base_url + url_path
    if not url_path:
        return
    
    # create directories
    local_path = url_path
    dir_name = os.path.dirname(local_path)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
    
    try:
        print(f"Downloading {url} to {local_path}")
        urllib.request.urlretrieve(url, local_path)
    except Exception as e:
        print(f"Failed to download {url}: {e}")

for f in files:
    download_file(f)
