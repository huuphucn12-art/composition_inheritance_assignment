from abc import ABC, abstractmethod

class TaxStrategy(ABC):
    @abstractmethod
    def calculate(self, amount: float) -> float:
        pass

class StandardVATTax(TaxStrategy):
    def calculate(self, amount: float) -> float:
        return amount * 0.1

class Invoice:
    def __init__(self, amount: float, tax_strategy: TaxStrategy):
        self.amount = amount
        self.tax_strategy = tax_strategy

    def get_total(self) -> float:
        return self.amount + self.tax_strategy.calculate(self.amount)

invoice = Invoice(1000, StandardVATTax())
print(invoice.get_total())


class Invoice:
    VAT_RATE = 0.1
    
    def __init__(self, amount: float):
        self.amount = amount

    def get_total(self) -> float:
        return self.amount * (1 + self.VAT_RATE)

invoice = Invoice(1000)
print(invoice.get_total())
