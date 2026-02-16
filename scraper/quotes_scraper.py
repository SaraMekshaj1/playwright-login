class QuotesScraper:
    def __init__(self, page, wait_time, logger):
        self.page = page
        self.wait_time = wait_time
        self.logger = logger

    def scrape(self, base_url):
        data = []
        self.page.goto(base_url)

        while True:
            self.page.wait_for_selector("div.quote")
            quotes = self.page.query_selector_all("div.quote")

            for q in quotes:
                data.append({
                    "text": q.query_selector("span.text").inner_text(),
                    "author": q.query_selector("small.author").inner_text()
                })

            next_btn = self.page.query_selector("li.next a")
            if not next_btn:
                break

            next_btn.click()
            self.page.wait_for_timeout(self.wait_time)

        return data
