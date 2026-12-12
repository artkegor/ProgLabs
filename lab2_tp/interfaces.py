from typing import Protocol

from game_objects import Unit


class Attacker(Protocol):
    def attack(self, unit: Unit) -> None:
        ...


class Moveable(Protocol):
    def move(self, x: int, y: int) -> None:
        ...
