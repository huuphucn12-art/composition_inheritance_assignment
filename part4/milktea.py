from abc import ABC, abstractmethod




class Drink(ABC):
    @abstractmethod
    def get_description(self) -> str:
        pass

    @abstractmethod
    def get_cost(self) -> int:
        pass

class MilkTea(Drink):
    def get_description(self) -> str:
        return "Trà sữa truyền thống"

    def get_cost(self) -> int:
        return 25000

class ToppingDecorator(Drink):
    def __init__(self, drink: Drink):
        self.drink = drink

class PearlTopping(ToppingDecorator):
    def get_description(self) -> str:
        return self.drink.get_description() + " + Trân châu đen"

    def get_cost(self) -> int:
        return self.drink.get_cost() + 5000  # Cộng thêm 5k

class CheeseFoamTopping(ToppingDecorator):
    def get_description(self) -> str:
        return self.drink.get_description() + " + Kem Cheese"

    def get_cost(self) -> int:
        return self.drink.get_cost() + 10000 # Cộng thêm 10k

my_order = MilkTea()
my_order = PearlTopping(my_order)
my_order = CheeseFoamTopping(my_order)

print("Món đã gọi:", my_order.get_description())
print("Tổng tiền:", my_order.get_cost(), "đ")



