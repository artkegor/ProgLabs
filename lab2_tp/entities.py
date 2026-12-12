from game_objects import Building, Unit


class Fort(Building):
    def __init__(
        self,
        obj_id: int,
        name: str,
        x: int,
        y: int,
        attack_damage: float = 35.0,
        is_built: bool = True,
    ) -> None:
        if attack_damage < 0:
            raise ValueError('Урон не может быть отрицательным.')
        super().__init__(obj_id, name, x, y, is_built=is_built)
        self._attack_damage = attack_damage

    def attack(self, unit: Unit) -> None:
        if not self.is_built():
            print(f'Крепость "{self.get_name()}" не достроена и не может стрелять!')
            return
        if not unit.is_alive():
            print(f'Цель "{unit.get_name()}" уже уничтожена.')
            return

        print(f'Крепость "{self.get_name()}" производит пушечный залп по "{unit.get_name()}"!')
        unit.receive_damage(self._attack_damage)


class MobileHome(Building):
    def __init__(
        self,
        obj_id: int,
        name: str,
        x: int,
        y: int,
        is_built: bool = True,
    ) -> None:
        super().__init__(obj_id, name, x, y, is_built=is_built)

    def move(self, x: int, y: int) -> None:
        if not self.is_built():
            print(f'Дом на колёсах "{self.get_name()}" не достроен и не может ехать!')
            return

        self._x = x
        self._y = y
        print(f'Дом на колёсах "{self.get_name()}" переехал в точку ({self._x}, {self._y}).')


class Archer(Unit):
    def __init__(
        self,
        obj_id: int,
        name: str,
        x: int,
        y: int,
        hp: float = 50.0,
        attack_damage: float = 15.0,
    ) -> None:
        if attack_damage < 0:
            raise ValueError('Урон не может быть отрицательным.')
        super().__init__(obj_id, name, x, y, hp)
        self._attack_damage = attack_damage

    def move(self, x: int, y: int) -> None:
        if not self.is_alive():
            print(f'Лучник "{self.get_name()}" мёртв и не может двигаться.')
            return

        self._x = x
        self._y = y
        print(f'Лучник "{self.get_name()}" переместился в точку ({self._x}, {self._y}).')

    def attack(self, unit: Unit) -> None:
        if not self.is_alive():
            print(f'Лучник "{self.get_name()}" мёртв и не может атаковать.')
            return
        if not unit.is_alive():
            print(f'Цель "{unit.get_name()}" уже уничтожена.')
            return

        print(f'Лучник "{self.get_name()}" стреляет из лука в "{unit.get_name()}"!')
        unit.receive_damage(self._attack_damage)
