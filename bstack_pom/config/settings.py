
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

BASE_URL = os.getenv("BASE_URL", "https://www.bstackdemo.com").rstrip("/")
TIMEOUT = int(os.getenv("TIMEOUT", "15"))

DATA_DIR = PROJECT_ROOT / "data"
SCREENSHOT_DIR = PROJECT_ROOT / "screenshots"
