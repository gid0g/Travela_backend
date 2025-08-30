import random
import re
from urllib.parse import urlsplit, urlunsplit


def generate_travel_times() -> dict:
    minutes_base = random.randint(5, 40)
    walk = minutes_base
    drive = max(3, int(minutes_base / 3))
    alt = max(5, int(minutes_base * 1.5))
    return {
        "duration": f"~{minutes_base}-{minutes_base+5} mins",
        "walkTime": f"{walk} mins",
        "driveTime": f"{drive} mins",
        "alternateTime": f"{alt} mins",
    }


def clean_image_url(url: str) -> str:
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))


def clean_title(text: str) -> str:
    # Remove numeric prefixes like "1. ", "23. " etc.
    return re.sub(r"^\s*\d+\.\s*", "", text or "").strip()
