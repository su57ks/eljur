import os
import codecs
from time import time
from json import load, dump
from config import CACHE_FILE_PATH, CACHE_UPDATE_INTERVAL

def create() -> None:
    if not os.path.exists(CACHE_FILE_PATH):
        with codecs.open(CACHE_FILE_PATH, "w", "utf_8_sig") as f:
            dump({}, f)

def get_data() -> dict:
    with codecs.open(CACHE_FILE_PATH, "r", "utf_8_sig") as f:
        data = load(f)
    return data

def get_date_data(date: str) -> dict:
    return get_data().get(date, {"updated_at": 0, "objects": []})

def is_fresh(date: str, max_age: int = CACHE_UPDATE_INTERVAL) -> bool:
    if time() - get_date_data(date)["updated_at"] > max_age:
        return False
    return True

def save_data(data: dict) -> None:
    with codecs.open(CACHE_FILE_PATH, "w", "utf_8_sig") as f:
        dump(data, f)

def save_date_data(date: str, data: dict) -> None:
    old_data = get_data()
    old_data[date] = data
    save_data(old_data)

def save_multi_data(data: dict) -> None:
    for key in data.keys():
        save_date_data(key, data[key])