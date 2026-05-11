from pydantic import BaseModel 


class CoinInfo(BaseModel):
    coin_id: str
    coin_name: str
    usd_price: float
    usd_24h_change: float
    usd_total_volume: float