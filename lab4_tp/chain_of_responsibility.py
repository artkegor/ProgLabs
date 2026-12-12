from abc import ABC, abstractmethod
from typing import Optional


class SupportHandler(ABC):
    def __init__(self) -> None:
        self._next_handler: Optional['SupportHandler'] = None

    def set_next(self, handler: 'SupportHandler') -> 'SupportHandler':
        self._next_handler = handler
        return handler

    def handle(self, difficulty_level: int, issue: str) -> None:
        if not self.try_handle(difficulty_level, issue):
            if self._next_handler is not None:
                self._next_handler.handle(difficulty_level, issue)
            else:
                print(f'[Система] Обращение не обработано: "{issue}"')

    @abstractmethod
    def try_handle(self, difficulty_level: int, issue: str) -> bool:
        pass


class BotSupport(SupportHandler):
    def try_handle(self, difficulty_level: int, issue: str) -> bool:
        if difficulty_level == 1:
            print(f'[Бот] Закрыл типовой запрос: "{issue}"')
            return True
        return False


class OperatorSupport(SupportHandler):
    def try_handle(self, difficulty_level: int, issue: str) -> bool:
        if difficulty_level == 2:
            print(f'[Оператор] Взял в работу: "{issue}"')
            return True
        return False


class EngineerSupport(SupportHandler):
    def try_handle(self, difficulty_level: int, issue: str) -> bool:
        if difficulty_level == 3:
            print(f'[Инженер] Разбирается со сбоем: "{issue}"')
            return True
        return False
