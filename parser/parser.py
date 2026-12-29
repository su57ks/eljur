from requests import Session
from config import ELJUR_LOGIN_URL, ELJUR_LOGIN, ELJUR_PASSWORD, ELJUR_URL, STUDENT_ID

class Parser():
    def __init__(self):
        self.session = Session()

    def login(self):
        r = self.session.post(
            url = ELJUR_LOGIN_URL,
            data = {"username": ELJUR_LOGIN, "password": ELJUR_PASSWORD}
        )
        self.session.get(r.json()["actions"][0]["url"])

    def week(self):
        r = self.session.get(f"{ELJUR_URL}/journal-app/u.{STUDENT_ID}")
        if "Загрузка..." in r.text:
            self.login()
            r = self.session.get(f"{ELJUR_URL}/journal-app/u.{STUDENT_ID}")
        return r.text