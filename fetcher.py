import aiohttp
import asyncio
import logging
from urllib.parse import urljoin
from model import CoinInfo

class CoinGeckoFetcher:
    def __init__(self, key: str):
        self._key = key
        self._api_url = "https://api.coingecko.com/api/v3/"

    async def fetch_coin(self, coin_id: str) -> CoinInfo:
        url_part = "coins/markets"
        url = urljoin(self._api_url, url_part)
        params = {
            "vs_currency": "usd",
            "ids": coin_id,
            "x_cg_demo_api_key": self._key
        }

        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params) as response:
                data = await response.json()
                logging.debug(f"Coin response: {data}")

                if not data:
                    return None

                if not isinstance(data, list):
                    return None

                data_item = data[0]
                result = CoinInfo(
                    coin_id=data_item["id"],
                    coin_name=data_item["name"],
                    usd_price=data_item["current_price"],
                    usd_24h_change=data_item["price_change_24h"],
                    usd_total_volume=data_item["total_volume"],
                )
                return result
        

    async def gather_coins(self, coin_names: List[str]) -> List[CoinInfo]:
        functions = [ self.fetch_coin(coin_name) for coin_name in coin_names ]
        results = await asyncio.gather(*functions)
        return results



