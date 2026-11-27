"""Требования безопасности (этап: анализ/тестирование).

- Маскирование номера карты (PCI DSS: пан нельзя хранить в открытом виде).
- Валидация номера карты по алгоритму Луна.
"""
import re


def mask_card(card_number: str) -> str:
    digits = re.sub(r"\D", "", card_number)
    if len(digits) < 10:
        raise ValueError("Слишком короткий номер карты")
    return f"{digits[:4]} **** **** {digits[-4:]}"


def luhn_valid(card_number: str) -> bool:
    digits = [int(d) for d in re.sub(r"\D", "", card_number)]
    if not digits:
        return False
    digits.reverse()
    total = 0
    for i, d in enumerate(digits):
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0
