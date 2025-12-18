from enum import Enum
from dataclasses import dataclass
from decimal import Decimal


class CoinType(Enum):
    value: int
    PENNY = 1
    NICKEL = 5
    DIME = 10
    QUARTER = 25


@dataclass
class CoinInput:
    pennies: int
    nickels: int
    dimes: int
    quarters: int


class CoinView:
    def get_input(self, prompt: str) -> str:
        return input(prompt)

    def show_message(self, s: str) -> None:
        print(s)

    def get_coin_input(self, coin_name: str) -> int:
        while True:
            try:
                return int( self.get_input(f"{coin_name}: ") )
            except ValueError:
                self.show_message("Invalid input. Please enter a number.")

    def get_coin_counts(self) -> CoinInput:
        return CoinInput(
            pennies=self.get_coin_input("Pennies"),
            nickels=self.get_coin_input("Nickels"),
            dimes=self.get_coin_input("Dimes"),
            quarters=self.get_coin_input("Quarters")
        )

    def show_total(self, total_cents: int) -> None:
        dollars = Decimal(total_cents) * Decimal("0.01")
        print(f"Total: ${dollars}")


class CoinController:
    def __init__(self):
        self.view = CoinView()

    def run(self):
        print("Running coin calculation application...")
        coin_counts = self.view.get_coin_counts()
        total = self.calculate_value(coin_counts)
        self.view.show_total(total)

    def calculate_value(self, coin_counts: CoinInput) -> int:
        return (coin_counts.pennies * CoinType.PENNY.value +
                coin_counts.nickels * CoinType.NICKEL.value +
                coin_counts.dimes * CoinType.DIME.value +
                coin_counts.quarters * CoinType.QUARTER.value)
