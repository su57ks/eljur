import asyncio
from datetime import datetime, time, date, timedelta
from aiogram import Bot
from config import GROUP_CHAT_ID, DAILY_DIGEST_HOUR, DAILY_DIGEST_MINUTE
from cache.json_cache import get_date_data
from config import CACHE_UPDATE_INTERVAL
from cache.json_cache import save_multi_data
from parser import Parser
from parser.utils import parse
import logging

logger = logging.getLogger(__name__)

def refresh_week(parser: Parser) -> None:
    save_multi_data(parse(parser.week()))


async def update_loop(parser: Parser, interval: int = CACHE_UPDATE_INTERVAL, retry_interval: int = 60) -> None:
    while True:
        try:
            logging.info("Run cache update")
            await asyncio.to_thread(refresh_week, parser)
            logging.info("Successful update")
            delay = interval
        except asyncio.CancelledError:
            logging.info("Stop loop")
            raise
        except Exception as e:
            logging.info(f"Update failed: {e}")
            delay = retry_interval
        await asyncio.sleep(delay)

async def daily_digest(bot: Bot) -> None:
    target_time = time(DAILY_DIGEST_HOUR, DAILY_DIGEST_MINUTE)
    
    while True:
        now = datetime.now().time()
        if now < target_time:
            delta = datetime.combine(datetime.today(), target_time) - datetime.combine(datetime.today(), now)
            await asyncio.sleep(delta.total_seconds())
        
        try:
            tomorrow = date.today() + timedelta(days=1)
            formatted_date = tomorrow.strftime("%d-%m-%Y")
            s = f"Расписание и дз на {formatted_date}"
            for lesson in get_date_data(formatted_date)["objects"]:
                s += f"{lesson["lesson_number"]}. {lesson["subject"]}. {lesson["time"]} ДЗ: {lesson["homework"]}\n"
            await bot.send_message(
                chat_id=GROUP_CHAT_ID,
                text=s
            )
            logging.info("Daily digest sent")
        except Exception as e:
            logging.info(f"[scheduler] digest failed: {e!r}")
        
        await asyncio.sleep((datetime.combine(tomorrow, target_time) - datetime.now()).total_seconds())