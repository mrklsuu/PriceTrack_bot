from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

from parser.base_parser import BaseParser


class AmazonParser(BaseParser):
    async def run(self):
        html = await self.get_html()
        self.parse_price(html)

    async def get_html(self):
        async with async_playwright() as p:

            browser = await p.chromium.launch_persistent_context(
                        user_data_dir='config/bowser_data',
                        headless=False
            )

            page = await browser.new_page()
            await page.goto(self.URL)
            html = await page.content()
            await browser.close()
            return html

    def parse_price(self, html):
        soup = BeautifulSoup(html, "html.parser")
        tag = soup.find("span", class_="a-offscreen")
        name_tag = soup.find("span", class_="a-size-large product-title-word-break")

        if not name_tag:
            raise ValueError("Name not found")

        if not tag:
            raise ValueError("Price not found")

        name_raw = name_tag.text.strip()
        self.name = name_raw.split(',')[0]

        raw = tag.text.strip()
        self.currency = ''.join(ch for ch in raw if not ch.isdigit() and ch not in "., ")
        number = ''.join(ch for ch in raw if ch.isdigit() or ch in ".,")
        self.price = float(number.replace(',', ''))