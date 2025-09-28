
import scrapy
from items import PlayerItem

class CricinfoSpider(scrapy.Spider):
    name = "cricinfo"
    start_urls = [
        "https://stats.espncricinfo.com/ci/engine/stats/index.html?class=1;template=results;type=batting"
    ]

    def parse(self, response):
        rows = response.css('table.engineTable tr.data1')
        for row in rows:
            item = PlayerItem()
            item['name'] = row.css('td a::text').get()
            item['team'] = None  # Add logic to extract team if available
            item['matches'] = row.css('td:nth-child(5)::text').get()
            item['runs'] = row.css('td:nth-child(7)::text').get()
            item['average'] = row.css('td:nth-child(9)::text').get()
            yield item