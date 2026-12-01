import os
import hashlib
import urllib.request

CACHE_DIR = os.path.expanduser("~/.local/share/curio")
IMG_CACHE_DIR = os.path.join(CACHE_DIR, "images")
os.makedirs(IMG_CACHE_DIR, exist_ok=True)

def get_image_cache_path(url):
    if not url:
        return None
    url_hash = hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]
    ext = ".jpg"
    if ".png" in url.lower():
        ext = ".png"
    elif ".webp" in url.lower():
        ext = ".webp"
    return os.path.join(IMG_CACHE_DIR, f"{url_hash}{ext}")

def fetch_and_cache_image(url, timeout=10):
    if not url:
        return None
    path = get_image_cache_path(url)
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return path

    headers = {"User-Agent": "CurioReader/1.0 (+https://github.com/meet-the-1337/curio-reader)"}
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status == 200:
                data = resp.read()
                if len(data) > 1000:
                    with open(path, "wb") as f:
                        f.write(data)
                    return path
    except Exception as e:
        print(f"Error caching image {url}: {e}")
    return None
