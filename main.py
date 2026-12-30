import asyncio
import logging
from config import LOG_LEVEL, LOG_FILE_PATH
from bot.bot import run_bot
from parser.parser import Parser
from cache.json_cache import create

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL.upper()),
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE_PATH, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

async def main():
    parser = Parser()
    create()
    await run_bot(parser)

if __name__ == "__main__":
    try:
        logging.info("Start main.py")
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Bot stopped by user")
    except Exception as e:
        logging.fatal(f"Bot stopped because {e}")