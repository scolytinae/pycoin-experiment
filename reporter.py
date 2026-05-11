from jinja2 import Environment, FileSystemLoader
from model import CoinInfo


class ReportRenderer:

    def __init__(self):
        self._env = Environment(loader=FileSystemLoader("templates"))


    def printReport(self, coin_info_list: List[CoinInfo], report_file_name: str):
        template = self._env.get_template("coin_report.j2.html")
        coins = [ coin_info.model_dump() for coin_info in coin_info_list if coin_info ]
        output = template.render(coins=coins)
        with open(report_file_name, "w") as f:
            f.write(output)