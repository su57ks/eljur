from requests import Session
from config import ELJUR_LOGIN_URL, ELJUR_LOGIN, ELJUR_PASSWORD, ELJUR_URL, STUDENT_ID, REQUEST_TIMEOUT
import logging

logger = logging.getLogger(__name__)

class Parser():
    def __init__(self):
        self.session = Session()

    def login(self):
        try:
            r = self.session.post(
                url = ELJUR_LOGIN_URL,
                data = {"username": ELJUR_LOGIN, "password": ELJUR_PASSWORD}, 
                timeout=REQUEST_TIMEOUT
            )
            if r.status_code == 200:
                self.session.get(r.json()["actions"][0]["url"], timeout=REQUEST_TIMEOUT)
                logging.info("Successfuly logged in")
            else:
                raise
        except Exception as e:
            logging.fatal(f"Auth failed because {e}")

    def week(self):
        try:
            r = self.session.get(f"{ELJUR_URL}/journal-app/u.{STUDENT_ID}", timeout=REQUEST_TIMEOUT)
            if ".dnevnik-day" not in r.text:
                logging.info("Cookies expired")
                self.login()
                r = self.session.get(f"{ELJUR_URL}/journal-app/u.{STUDENT_ID}", timeout=REQUEST_TIMEOUT)
            if r.status_code == 200:
                logging.info("Successfuly get week dairy")
                return r.text
            return ""
        except Exception as e:
             logging.fatal(f"Auth failed because {e}")