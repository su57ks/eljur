import asyncio

from config import CACHE_UPDATE_INTERVAL
from cache.json_cache import save_multi_data
from parser import Parser
from parser.utils import parse


def refresh_week(parser: Parser) -> None:
    save_multi_data(parse(parser.week()))


async def update_loop(parser: Parser, interval: int = CACHE_UPDATE_INTERVAL, retry_interval: int = 60) -> None:
    while True:
        try:
            print("run a update")
            await asyncio.to_thread(refresh_week, parser)
            delay = interval
        except Exception as e:
            print(f"[scheduler] refresh failed: {e!r}")
            delay = retry_interval
        await asyncio.sleep(delay)
