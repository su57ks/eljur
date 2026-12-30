from requests import Session
from config import ELJUR_LOGIN_URL, ELJUR_LOGIN, ELJUR_PASSWORD, ELJUR_URL, STUDENT_ID, REQUEST_TIMEOUT

class Parser():
    def __init__(self):
        self.session = Session()

    def login(self):
        r = self.session.post(
            url = ELJUR_LOGIN_URL,
            data = {"username": ELJUR_LOGIN, "password": ELJUR_PASSWORD}, 
            timeout=REQUEST_TIMEOUT
        )
        self.session.get(r.json()["actions"][0]["url"], timeout=REQUEST_TIMEOUT)

    def week(self):
        r = self.session.get(f"{ELJUR_URL}/journal-app/u.{STUDENT_ID}", timeout=REQUEST_TIMEOUT)
        if "Загрузка..." in r.text:
            self.login()
            r = self.session.get(f"{ELJUR_URL}/journal-app/u.{STUDENT_ID}", timeout=REQUEST_TIMEOUT)
        return r.text