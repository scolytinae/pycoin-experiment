import os
import logging
import asyncio
from dotenv import load_dotenv
from argparse import ArgumentParser
from reporter import ReportRenderer
from database import DatabaseSqliteUsager

load_dotenv()

logging.basicConfig(level=logging.DEBUG)
database_file = os.getenv("DATABASE_FILENAME")

async def generate_report(report_file_name: str):
    reporter = ReportRenderer()
    db_usager = DatabaseSqliteUsager(database_file)
    if not db_usager.db_exists():
        logging.warning(f"Database with coins not exists! File: {database_file}")
        return

    coins = await db_usager.get_coins()
    reporter.printReport(coins, report_file_name)


if __name__ == "__main__":
    parser = ArgumentParser(
        prog='Coin report generator'
    )
    parser.add_argument("report")
    args = parser.parse_args()

    asyncio.run(generate_report(args.report))