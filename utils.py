# utils.py
import json
import logging
from config import LOG_FILE

# --- Logger Setup ---
logger = logging.getLogger("MediaPlayer")
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
file_handler.setFormatter(formatter)

if not logger.hasHandlers():
    logger.addHandler(file_handler)

# --- JSON Helpers ---
def save_json(filepath, data):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    logger.info(f"Saved JSON file: {filepath}")

def load_json(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        logger.info(f"Loaded JSON file: {filepath}")
        return data
    except FileNotFoundError:
        logger.warning(f"JSON file not found: {filepath}")
        return []
