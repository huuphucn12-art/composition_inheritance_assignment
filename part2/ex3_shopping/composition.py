from abc import ABC, abstractmethod


class Cart(ABC):
    @abstractmethod
    def add(self, item: str):
        pass

    @abstractmethod
    def add_all(self, items: list[str]):
        pass

    @abstractmethod
    def get_items(self) -> list[str]:
        pass

class CStandardCart(Cart):
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def add_all(self, items):
        for item in items:
            self.add(item)

    def get_items(self):
        return self.items

class CCountingCart(Cart):
    def __init__(self, cart):
        self.cart = cart
        self.added_count = 0

    def add(self, item):
        self.added_count += 1
        self.cart.add(item)

    def add_all(self, items):
        self.added_count += len(items)
        self.cart.add_all(items)

    def get_items(self):
        return self.cart.get_items()


