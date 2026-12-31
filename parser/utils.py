from time import time
from bs4 import BeautifulSoup

def parse(page: str) -> dict:
    soup = BeautifulSoup(page, "html.parser")
    days = {}
    for day in soup.select(".dnevnik-day"):
        lessons = []
        title = day.select_one(".dnevnik-day__title")
        day_text = title.get_text(strip=True) if title else ""
        day_ = day_text.split(", ")[1].split(".")[0]
        month = day_text.split(", ")[1].split(".")[1]

        for lesson in day.select(".dnevnik-lesson"):
            l = {}
            l["lesson_number"] = int(lesson.select_one(".dnevnik-lesson__number").get_text(strip=True).rstrip("."))
            l["time"] = lesson.select_one(".dnevnik-lesson__time").get_text(strip=True)
            l["subject"] = lesson.select_one(".js-rt_licey-dnevnik-subject").get_text(strip=True)

            task = lesson.select_one(".dnevnik-lesson__task")
            l["homework"] = task.get_text(" ", strip=True) if task else ""

            l["teacher"] = "?TODO"
            l["room"] = "?TODO"

            lessons.append(l)

        days[f"{day_}-{month}-2026"] = {"updated_at": int(time()), "objects": lessons}
    return days

def validate(date: str):
    try:
        day = date.split("-")[0]
        month = date.split("-")[1]
        year = date.split("-")[2]
        if len(day) == 2 and 2 == len(month) and 4 == len(year):
            return True
    except:
        pass
    return False