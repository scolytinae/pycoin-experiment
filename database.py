import aiosqlite
import logging
from pathlib import Path
from urllib import parse
from model import CoinInfo

class DatabaseSqliteUsager:

    def __init__(self, database_file_path: str):
        self._database_file_path = Path(database_file_path)
        logging.debug(f"Database path: {self._database_file_path}")

    async def init_db(self):
        sql_query = """
            create table if not exists coin_info(
                coin_id text not null,
                tm datetime not null default current_timestamp,
                coin_name text not null,
                coin_usd_price double not null,
                coin_24h_change double not null,
                coin_total_volume double not null,

                primary key (coin_id, tm)
            )
        """

        async with aiosqlite.connect(self._database_file_path) as db:
            await db.execute(sql_query)
            await db.commit()


    def db_exists(self) -> bool:
        return self._database_file_path.exists()


    async def append_coins(self, coin_info_list: List[CoinInfo]):
        sql_query = """
            insert into coin_info(
                coin_id,
                coin_name,
                coin_usd_price,
                coin_24h_change,
                coin_total_volume
            ) values (?, ?, ?, ?, ?)
        """

        data = [
            (
                coin_info.coin_id,
                coin_info.coin_name,
                coin_info.usd_price,
                coin_info.usd_24h_change,
                coin_info.usd_total_volume
            ) for coin_info in coin_info_list if coin_info is not None
        ]

        async with aiosqlite.connect(self._database_file_path) as db:
            await db.executemany(sql_query, data)
            await db.commit()


    async def get_coins(self) -> List[CoinInfo]:
        sql_query = """
            with max_tm_coin as (
                select 
                    coin_id, max(tm) as max_tm 
                from 
                    coin_info
                group by
                    coin_id
            )
            select 
                c.coin_id,
                c.tm,
                c.coin_name,
                c.coin_usd_price,
                c.coin_24h_change,
                c.coin_total_volume
            from 
                coin_info c
            join max_tm_coin mc on 
                mc.coin_id = c.coin_id and
                mc.max_tm = c.tm 
        """
        
        async with aiosqlite.connect(self._database_file_path) as db:
            db.row_factory = aiosqlite.Row
            cursor = await db.execute(sql_query)
            coins = [
                CoinInfo(
                    coin_id=row["coin_id"],
                    coin_name=row["coin_name"],
                    usd_price=row["coin_usd_price"],
                    usd_24h_change=row["coin_24h_change"],
                    usd_total_volume=row["coin_total_volume"]
                ) async for row in cursor
            ]
            return coins
            
       