import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ELJUR_LOGIN = os.getenv("ELJUR_LOGIN")
ELJUR_PASSWORD = os.getenv("ELJUR_PASSWORD")
GROUP_CHAT_ID = int(os.getenv("GROUP_CHAT_ID"))
SCHOOL_DOMAIN = os.getenv("SCHOOL_DOMAIN")
STUDENT_ID = os.getenv("STUDENT_ID")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
SECOND_ADMIN_ID = int(os.getenv("SECOND_ADMIN_ID"))
ADMINS = [ADMIN_ID, SECOND_ADMIN_ID]

ELJUR_URL = f"https://{SCHOOL_DOMAIN}.eljur.ru"
ELJUR_LOGIN_URL = f"{ELJUR_URL}/ajaxauthorize"
REQUEST_TIMEOUT = 10  

CACHE_FILE_PATH = "data/cache.json"
CACHE_UPDATE_INTERVAL = 3600  

CHANGES_FILE_PATH = "data/changes.json"

DAILY_DIGEST_HOUR = 17
DAILY_DIGEST_MINUTE = 0

LOG_FILE_PATH = "logs/bot.log"
LOG_LEVEL = "INFO"