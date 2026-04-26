from urllib.parse import urlparse
from parser.base_parser import BaseParser
from parser.sites.amazon_parser import AmazonParser


class ParserFactory:
    def __init__(self, URL: str):
        self.URL = URL
        self.domain = urlparse(URL).netloc.replace("www.", "")
    def create_parser(self) -> BaseParser | None:
        if self.domain == "amazon.com":
            return AmazonParser(self.URL)

        if self.domain == "alza.com":
            return None

        return None