## Домашнее задание — CoinGecko Dashboard

Напиши скрипт который дёргает CoinGecko API и собирает данные по 5-7 монетам — цена, изменение за 24 часа, объём торгов. Запусти его несколько раз с интервалом — данные должны накапливаться в SQLite. На основе того что накопилось — сгенерируй HTML-отчёт с таблицей, где изменение за 24 часа подсвечено зелёным или красным.

Стек: aiohttp, asyncio.gather, Pydantic, aiosqlite, Jinja2

Структура:
```
coingecko/
├── client.py
├── models.py
├── database.py
├── report.py
├── templates/report.html
└── main.py
```

## Что использовать

### aiohttp — асинхронный запрос:

```python
async with aiohttp.ClientSession() as session:
    async with session.get(url, params=params) as response:
        data = await response.json()
```

### asyncio.gather — параллельные запросы:

``` python
results = await asyncio.gather(
    fetch_coin("bitcoin"),
    fetch_coin("ethereum"),
    fetch_coin("solana"),
)
```

### Pydantic — модель:

```python
class Coin(BaseModel):
    usd: float
    usd_24h_change: float
    usd_24h_vol: float
```

### aiosqlite — запись в БД:

```python
async with aiosqlite.connect("coins.db") as db:
    await db.execute(
        "INSERT INTO prices VALUES (?, ?, ?, ?)",
        (name, price, change, timestamp)
    )
    await db.commit()

```

### Jinja2 — рендер шаблона:

```python
env = Environment(loader=FileSystemLoader("templates"))
template = env.get_template("report.html")
html = template.render(coins=coins)
```

### Jinja2 — шаблон:

```j2
{% for coin in coins %}
<tr style="color: {{ 'green' if coin.change > 0 else 'red' }}">
    <td>{{ coin.name }}</td>
    <td>{{ coin.price }}</td>
    <td>{{ coin.change }}%</td>
</tr>
{% endfor %}
```

## Таблетка для памяти

### Запрос информации по монете
```bash
curl --request GET "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&x_cg_demo_api_key=<API_KEY>"
```

## Что получилось в итоге

### Главные два скрипта

* `gather_coins.py` - собираем информацию по монетам и складываем ее в БД. Путь до БД определен в .evn
* `generate_report.py report-file-name.html` - генерируем отчет по БД и шаблону из `templates`

### Что лежит в остальных файлах

* `database.py` - класс отвечающий за чтение и запись `CoinInfo` в `sqlite3`
* `model.py` - класс-модель `pydantic`
* `fetcher.py` - класс с обращениями к `CoinGecko API`
* `reporter.py` - класс для генерации отчета из шаблона.
