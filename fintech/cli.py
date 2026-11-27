"""Демонстрационный CLI (этап: внедрение — приёмка пользователем)."""
from decimal import Decimal
from .models import Account
from .services import BankingService
from .security import luhn_valid, mask_card


def main() -> None:
    service = BankingService()
    alice = Account(owner="Алиса Иванова")
    bob = Account(owner="Борис Петров")

    print("=== Fintech Pay: демо ===")
    service.deposit(alice, Decimal("1000.00"))
    service.deposit(bob, Decimal("200.00"))
    service.transfer(alice, bob, Decimal("350.00"))

    for acc in (alice, bob):
        print(f"{acc.owner} ({acc.account_id}): баланс {acc.balance}")
        for tx in acc.transactions:
            print(f"  [{tx.status.value}] {tx.tx_type.value}: {tx.amount}")

    card = "4532015112830366"
    print(f"Карта {mask_card(card)}: валидна по Луну = {luhn_valid(card)}")


if __name__ == "__main__":
    main()
