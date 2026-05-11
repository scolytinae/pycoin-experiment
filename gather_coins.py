import logging
import asyncio
from dotenv import dotenv_values
from database import DatabaseSqliteUsager
from fetcher import CoinGeckoFetcher

logging.basicConfig(level=logging.DEBUG)

from dotenv import dotenv_values

config = {
    **dotenv_values(".env"),         # public
    **dotenv_values(".env.secret")   # private keys
}

database_file = config["DATABASE_FILENAME"]
coingecko_key = config["COINGECKO_KEY"]
coin_ids = [ item.strip() for item in config["COINS"].split(',') ]
 
async def main():
    db = DatabaseSqliteUsager(database_file)
    if (not db.db_exists()): 
        logging.debug(f"No database detected in {database_file}. Try to create new one.")
        await db.init_db()
        logging.debug(f"Database {database_file} created and inited.")

    coin_fetcher = CoinGeckoFetcher(coingecko_key)
    logging.debug("Featching coins from coingecko API...")
    coin_infos = await coin_fetcher.gather_coins(coin_ids)
    logging.debug(f"Received some coin info: {coin_infos}")
    logging.debug("Saving coin info to database...")
    await db.append_coins(coin_infos)

if __name__ == "__main__":
    asyncio.run(main())
    

