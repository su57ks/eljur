import os
import codecs
from json import load, dump
from config import CACHE_FILE_PATH, CACHE_UPDATE_INTERVAL

def create() -> None:
    if not os.path.exists(CACHE_FILE_PATH):
        with codecs.open(CACHE_FILE_PATH, "w", "utf_8_sig") as f:
            pass

def get_data(date: str) -> dict:
    with codecs.open(CACHE_FILE_PATH, "r", "utf_8_sig") as f:
        data = load(f)
    return data.get(date, None)