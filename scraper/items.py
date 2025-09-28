
import scrapy

class PlayerItem(scrapy.Item):
    name = scrapy.Field()
    team = scrapy.Field()
    matches = scrapy.Field()
    runs = scrapy.Field()
    average = scrapy.Field()

class MatchItem(scrapy.Item):
    date = scrapy.Field()
    team1 = scrapy.Field()
    team2 = scrapy.Field()
    winner = scrapy.Field()