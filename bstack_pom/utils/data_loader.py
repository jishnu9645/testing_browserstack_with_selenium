import json
from pathlib import Path

from config import settings


def load_json(file_name):
    """data/ folder-ലെ JSON file വായിക്കുന്നു. പൂർണ്ണ path കൊടുത്താൽ അതും ഉപയോഗിക്കും."""
    path = Path(file_name)
    if not path.is_absolute():
        path = settings.DATA_DIR / path
    with path.open(encoding="utf-8") as f:
        return json.load(f)
