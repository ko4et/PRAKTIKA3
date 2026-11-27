"""Модульные тесты (этап: тестирование)."""
from decimal import Decimal
import unittest

from fintech.models import Account, TxStatus
from fintech.services import BankingService, InsufficientFundsError, InvalidAmountError
from fintech.security import luhn_valid, mask_card


class TestBankingService(unittest.TestCase):
    def setUp(self):
        self.svc = BankingService()
        self.a = Account(owner="A")
        self.b = Account(owner="B")

    def test_deposit_increases_balance(self):
        self.svc.deposit(self.a, Decimal("100.00"))
        self.assertEqual(self.a.balance, Decimal("100.00"))

    def test_withdraw_decreases_balance(self):
        self.svc.deposit(self.a, Decimal("100.00"))
        self.svc.withdraw(self.a, Decimal("40.00"))
        self.assertEqual(self.a.balance, Decimal("60.00"))

    def test_withdraw_insufficient_funds(self):
        with self.assertRaises(InsufficientFundsError):
            self.svc.withdraw(self.a, Decimal("10.00"))

    def test_negative_amount_rejected(self):
        with self.assertRaises(InvalidAmountError):
            self.svc.deposit(self.a, Decimal("-5"))

    def test_transfer_moves_money(self):
        self.svc.deposit(self.a, Decimal("500.00"))
        self.svc.transfer(self.a, self.b, Decimal("120.00"))
        self.assertEqual(self.a.balance, Decimal("380.00"))
        self.assertEqual(self.b.balance, Decimal("120.00"))

    def test_failed_transfer_rejected_in_history(self):
        tx = self.svc.transfer(self.a, self.b, Decimal("10.00"),) if False else None
        try:
            self.svc.transfer(self.a, self.b, Decimal("10.00"))
        except InsufficientFundsError:
            pass
        self.assertEqual(self.a.transactions[0].status, TxStatus.REJECTED)


class TestSecurity(unittest.TestCase):
    def test_luhn_valid(self):
        self.assertTrue(luhn_valid("4532015112830366"))

    def test_luhn_invalid(self):
        self.assertFalse(luhn_valid("4532015112830367"))

    def test_mask(self):
        self.assertEqual(mask_card("4532015112830366"), "4532 **** **** 0366")


if __name__ == "__main__":
    unittest.main()
