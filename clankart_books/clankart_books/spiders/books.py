import scrapy
# scrapy crawl <spider name> --> run this in terminal
# check settings.py for file location and crawling limit.

class BookSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["www.clankart.com"]
    start_urls = [
        "https://www.clankart.com/books/view-all",
    ]

    def parse(self, response):
        for book in response.css("div.adv-card"):
            yield {
                "book_title": book.css("h3.item-heading::text").get(),
                "book_price": book.css("div>span.price::text").get(),
                "upload_time": book.css("div>span.text-muted::text").get()
            }

        next_page = response.css("div.Zebra_Pagination > ol.pagination > li.page-item a:contains('»')::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)
