"""Бизнес-логика платежей (этап: разработка)."""
from decimal import Decimal
from .models import Account, Transaction, TxType, TxStatus


class InsufficientFundsError(Exception):
    """Недостаточно средств на счёте."""


class InvalidAmountError(Exception):
    """Сумма операции некорректна (<= 0)."""


class BankingService:
    """Сервис операций: депозит, снятие, перевод между счетами."""

    def deposit(self, account: Account, amount: Decimal) -> Transaction:
        self._check_amount(amount)
        tx = Transaction(amount=amount, tx_type=TxType.DEPOSIT)
        account.balance += amount
        tx.complete()
        account._log(tx)
        return tx

    def withdraw(self, account: Account, amount: Decimal) -> Transaction:
        self._check_amount(amount)
        if account.balance < amount:
            tx = Transaction(amount=amount, tx_type=TxType.WITHDRAW)
            tx.reject()
            account._log(tx)
            raise InsufficientFundsError(
                f"Баланс {account.balance}, требуется {amount}"
            )
        tx = Transaction(amount=amount, tx_type=TxType.WITHDRAW)
        account.balance -= amount
        tx.complete()
        account._log(tx)
        return tx

    def transfer(self, src: Account, dst: Account, amount: Decimal) -> Transaction:
        tx = Transaction(amount=amount, tx_type=TxType.TRANSFER, target=dst.account_id)
        try:
            self.withdraw(src, amount)
        except InsufficientFundsError:
            tx.reject()
            src._log(tx)
            raise
        self.deposit(dst, amount)
        tx.complete()
        src._log(tx)
        return tx

    @staticmethod
    def _check_amount(amount: Decimal) -> None:
        if amount <= 0:
            raise InvalidAmountError("Сумма операции должна быть больше нуля")
