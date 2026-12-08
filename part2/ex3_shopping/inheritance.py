from abc import abstractmethod, ABC

class Shopping(ABC):
    @abstractmethod
    def add(self, item: str):
        pass

    @abstractmethod
    def add_all(self,items: list[str]):
        pass

    @abstractmethod
    def get_items(self):
        pass

class IShoppingCart(Shopping):
    def __init__(self):
        self.items = []

    def add(self, item: str):
        self.items.append(item)

    def add_all(self, items: list[str]):
        # self.items.extend(items) # Lần 1
        for item in items: # Lần 2
            self.add(item)

    def get_items(self):
        return self.items


class ICountingCart(IShoppingCart):
    def __init__(self):
        super().__init__()
        self.added_count = 0

    def add(self, item):
        self.added_count += 1
        super().add(item)

    def add_all(self, items):
        self.added_count += len(items)
        super().add_all(items)

