import math
from decimal import Decimal, InvalidOperation
from typing import Optional, Protocol, Union

Amount = Union[int, float, Decimal]


class Notifier(Protocol):
    def send(self, account_number: str, message: str) -> None:
        ...


def _to_decimal(value: Amount) -> Decimal:
    if isinstance(value, bool):
        raise ValueError('Сумма должна быть числом')
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError('Сумма должна быть конечным числом')
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError('Некорректное значение суммы') from exc


class BankAccount:
    def __init__(
        self,
        account_number: str,
        balance: Amount = 0,
        notifier: Optional[Notifier] = None,
    ) -> None:
        if not isinstance(account_number, str) or not account_number.strip():
            raise ValueError('Номер счёта не может быть пустым')

        initial_balance = _to_decimal(balance)
        if initial_balance < 0:
            raise ValueError('Начальный баланс не может быть отрицательным')

        self.account_number = account_number
        self._balance = initial_balance
        self.notifier = notifier

    def deposit(self, amount: Amount) -> None:
        value = _to_decimal(amount)
        if value <= 0:
            raise ValueError('Сумма пополнения должна быть положительной')

        self._balance += value
        if self.notifier is not None:
            self.notifier.send(self.account_number, f'Пополнение: +{value}')

    def withdraw(self, amount: Amount) -> None:
        value = _to_decimal(amount)
        if value <= 0:
            raise ValueError('Сумма снятия должна быть положительной')
        if value > self._balance:
            raise ValueError('Недостаточно средств')

        self._balance -= value
        if self.notifier is not None:
            self.notifier.send(self.account_number, f'Снятие: -{value}')

    def transfer(self, target: 'BankAccount', amount: Amount) -> None:
        if target is self:
            raise ValueError('Нельзя перевести средства на тот же счёт')

        self.withdraw(amount)
        target.deposit(amount)

    def get_balance(self) -> Decimal:
        return self._balance
