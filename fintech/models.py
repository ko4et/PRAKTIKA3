"""Модели предметной области (этап: проектирование)."""
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from decimal import Decimal
import uuid


class TxType(str, Enum):
    DEPOSIT = "deposit"
    WITHDRAW = "withdraw"
    TRANSFER = "transfer"


class TxStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    REJECTED = "rejected"


@dataclass
class Transaction:
    """Единица финансовой операции."""
    amount: Decimal
    tx_type: TxType
    tx_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    status: TxStatus = TxStatus.PENDING
    created_at: datetime = field(default_factory=datetime.now)
    target: str | None = None  # счёт получателя для TRANSFER

    def complete(self) -> None:
        self.status = TxStatus.COMPLETED

    def reject(self) -> None:
        self.status = TxStatus.REJECTED


@dataclass
class Account:
    """Счёт клиента с историей операций."""
    owner: str
    balance: Decimal = Decimal("0.00")
    transactions: list = field(default_factory=list)
    account_id: str = field(default_factory=lambda: "ACC-" + uuid.uuid4().hex[:8])

    def _log(self, tx: Transaction) -> None:
        self.transactions.append(tx)
