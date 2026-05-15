import scrapy
from scrapy.http import Response
from typing import Any, Iterable


class BookCrawlerSpider(scrapy.Spider):
    """
    Enterprise Async Spider to crawl the entire books domain.
    Demonstrates deep crawling and pagination handling.
    """

    name = "book_crawler"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/catalogue/page-1.html"]

    def parse(self, response: Response) -> Iterable[Any]:
        """
        Extracts book nodes and automatically handles pagination.
        Yields data directly to the pipeline.
        """
        # Select all book containers on the current page
        books = response.css("article.product_pod")

        for book in books:
            # Yielding a standard dictionary bypasses local path import errors
            yield {
                "title": book.css("h3 a::attr(title)").get(),
                "price": book.css("div.product_price p.price_color::text").get(),
                "rating": book.css("p.star-rating::attr(class)").get(),
                "availability": book.css(
                    "div.product_price p.instock.availability::text"
                ).getall(),
            }

        # Handle Asynchronous Pagination (Find the 'Next' button)
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            # Tell Scrapy to follow the link and run this same function again
            yield response.follow(next_page, callback=self.parse)
