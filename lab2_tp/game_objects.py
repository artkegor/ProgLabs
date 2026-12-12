from abc import ABC


class GameObject(ABC):
    def __init__(self, obj_id: int, name: str, x: int, y: int) -> None:
        self._id = obj_id
        self._name = name
        self._x = x
        self._y = y

    def get_id(self) -> int:
        return self._id

    def get_name(self) -> str:
        return self._name

    def get_x(self) -> int:
        return self._x

    def get_y(self) -> int:
        return self._y

    def __repr__(self) -> str:
        return (
            f'{self.__class__.__name__}(id={self._id}, name={self._name!r}, '
            f'pos=({self._x}, {self._y}))'
        )


class Building(GameObject):
    def __init__(
        self,
        obj_id: int,
        name: str,
        x: int,
        y: int,
        is_built: bool = False,
    ) -> None:
        super().__init__(obj_id, name, x, y)
        self._is_built = is_built

    def is_built(self) -> bool:
        return self._is_built

    def set_built(self, built: bool) -> None:
        self._is_built = built


class Unit(GameObject):
    def __init__(
        self,
        obj_id: int,
        name: str,
        x: int,
        y: int,
        hp: float,
    ) -> None:
        if hp < 0:
            raise ValueError('Здоровье (HP) не может быть отрицательным.')
        super().__init__(obj_id, name, x, y)
        self._hp = float(hp)

    def is_alive(self) -> bool:
        return self._hp > 0.0

    def get_hp(self) -> float:
        return self._hp

    def receive_damage(self, damage: float) -> None:
        if damage < 0:
            raise ValueError('Урон не может быть отрицательным.')
        if not self.is_alive():
            print(f'[{self.get_name()}] уже уничтожен.')
            return

        self._hp = max(0.0, self._hp - damage)
        print(f'[{self.get_name()}] получил {damage} урона. Текущее HP: {self._hp}')

        if not self.is_alive():
            print(f'[{self.get_name()}] погиб!')
