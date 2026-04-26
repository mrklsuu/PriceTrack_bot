from abc import ABC, abstractmethod


class BaseParser(ABC):
    def __init__(self, URL: str):
        self.URL = URL
        self.price: float | None = None
        self.currency: str | None = None
        self.name: str |None = None

    @abstractmethod
    async def run(self) -> None:
        pass

    def get_price(self) -> float | None:
        return self.price

    def get_currency(self) -> str | None:
        return self.currency

    def get_name(self):
        return self.name

