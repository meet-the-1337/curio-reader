import os
import json
import random
import urllib.request
from cache import fetch_and_cache_image

CURATED_FILE = os.path.join(os.path.dirname(__file__), "curated_stories.json")

def load_curated_lessons(channel=None):
    if not os.path.exists(CURATED_FILE):
        return []
    try:
        with open(CURATED_FILE, "r") as f:
            all_s = json.load(f)
        if channel:
            return [s for s in all_s if s.get("channel") == channel]
        return all_s
    except Exception:
        return []

class StoryFetcher:
    def __init__(self):
        self.headers = {"User-Agent": "CurioReader/1.0 (+https://github.com/meet-the-1337/curio-reader)"}
        self.channel_indices = {
            "wildlife": 0,
            "cosmos": 0,
            "thinkers": 0,
            "wisdom": 0
        }

    def get_next_lesson(self, channel):
        lessons = load_curated_lessons(channel)
        if not lessons:
            return None

        idx = self.channel_indices.get(channel, 0)
        lesson = lessons[idx % len(lessons)]
        self.channel_indices[channel] = idx + 1

        # Cache image if not already cached
        img_url = lesson.get("image_url")
        if img_url and not lesson.get("cached_image"):
            lesson["cached_image"] = fetch_and_cache_image(img_url)

        return lesson

    def get_channel_lessons(self, channel):
        return load_curated_lessons(channel)
