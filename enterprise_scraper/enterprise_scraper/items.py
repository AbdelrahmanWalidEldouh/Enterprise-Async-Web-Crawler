import scrapy


class EnterpriseScraperItem(scrapy.Item):
    """
    Data Schema Definition using OOP.
    Defines the exact structure for extracted book data.
    """

    title = scrapy.Field()
    price = scrapy.Field()
    rating = scrapy.Field()
    availability = scrapy.Field()
