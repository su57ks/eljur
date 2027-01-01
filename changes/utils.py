import os
import codecs
from time import time
from json import load, dump
from config import CHANGES_FILE_PATH

def create_changes() -> None:
    if not os.path.exists(CHANGES_FILE_PATH):
        with codecs.open(CHANGES_FILE_PATH, "w", "utf_8_sig") as f:
            dump([], f)

def get_changes() -> list:
    with codecs.open(CHANGES_FILE_PATH, "r", "utf_8_sig") as f:
        data = load(f)
    return data


def save_changes(data: dict) -> None:
    with codecs.open(CHANGES_FILE_PATH, "w", "utf_8_sig") as f:
        dump(data, f)

def add_change(data: dict) -> None:
    d = get_changes()
    d.append(data)
    save_changes(d)

def get_new_id() -> int:
    return len(get_changes()) + 1

def get_change(id: int):
    return get_changes()[id - 1]

def update_change(data: dict, id: int) -> None:
    old = get_changes()
    old[id] = data
    save_changes(old)