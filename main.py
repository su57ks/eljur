import asyncio
from bot import run_bot
from parser.parser import Parser
from cache.scheduler import update_loop

async def main():
    parser = Parser()
    asyncio.create_task(update_loop(parser))
    await run_bot(parser)

if __name__ == "__main__":
    asyncio.run(main())