from abc import ABC, abstractmethod
from typing import Optional


class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass


class CardPayment(PaymentStrategy):
    def pay(self, amount: float) -> None:
        print(f'Оплата {amount} руб. банковской картой прошла успешно.')


class SBPPayment(PaymentStrategy):
    def pay(self, amount: float) -> None:
        print(f'Оплата {amount} руб. по QR-коду через СБП выполнена.')


class CryptoPayment(PaymentStrategy):
    def pay(self, amount: float) -> None:
        print(f'Оплата {amount} руб. переведена в криптовалюте.')


class ShoppingCart:
    def __init__(self) -> None:
        self._strategy: Optional[PaymentStrategy] = None

    def set_payment_strategy(self, strategy: PaymentStrategy) -> None:
        self._strategy = strategy

    def checkout(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError('Сумма оплаты должна быть положительной.')
        if self._strategy is None:
            print('Ошибка: выберите способ оплаты!')
            return
        self._strategy.pay(amount)
