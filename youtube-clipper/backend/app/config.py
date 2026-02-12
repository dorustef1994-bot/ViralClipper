import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
TEMP_DIR = BASE_DIR / "temp"
TEMP_DIR.mkdir(exist_ok=True)

DOWNLOADS_DIR = TEMP_DIR / "downloads"
DOWNLOADS_DIR.mkdir(exist_ok=True)

CLIPS_DIR = TEMP_DIR / "clips"
CLIPS_DIR.mkdir(exist_ok=True)

MAX_CLIPS = 8
MIN_CLIPS = 5
MIN_CLIP_DURATION = 15
MAX_CLIP_DURATION = 60
MIN_GAP_BETWEEN_CLIPS = 10

CLEANUP_INTERVAL_MINUTES = 30
FILE_RETENTION_HOURS = 1

VIRAL_KEYWORDS = {
    "high": ["amazing", "crazy", "shocking", "unbelievable", "insane", "holy", "wow", "omg", "wtf", "incredible", "mind-blowing", "epic"],
    "medium": ["wait", "but", "actually", "literally", "seriously", "honestly", "really", "suddenly", "unexpected", "surprising"],
    "low": ["interesting", "cool", "nice", "good", "great", "awesome", "perfect", "exactly"]
}

VIRAL_KEYWORD_SCORES = {
    "high": 5,
    "medium": 3,
    "low": 2
}

PUNCTUATION_SCORES = {
    "!": 2,
    "?": 2
}

IDEAL_SENTENCE_MIN_WORDS = 5
IDEAL_SENTENCE_MAX_WORDS = 15

CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173"
]

BACKEND_PORT = 8000
BACKEND_HOST = "0.0.0.0"
