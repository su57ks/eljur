import asyncio
from bot import run_bot
from parser.parser import Parser

async def main():
    parser = Parser()
    await run_bot(parser)

if __name__ == "__main__":
    asyncio.run(main())