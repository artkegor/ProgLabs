from entities import Archer, Fort, MobileHome


def main() -> None:
    print('--- Создание игровых объектов ---')
    archer_1 = Archer(obj_id=1, name='Лучник А', x=2, y=5, hp=40.0, attack_damage=12.0)
    archer_2 = Archer(obj_id=2, name='Лучник Б', x=4, y=5, hp=25.0, attack_damage=8.0)
    fort = Fort(obj_id=10, name='Бастион', x=10, y=10, attack_damage=20.0, is_built=True)
    mobile_home = MobileHome(obj_id=20, name='Повозка', x=0, y=0, is_built=True)

    print(archer_1)
    print(fort)
    print(mobile_home)
    print(f'Крепость построена? {"Да" if fort.is_built() else "Нет"}')

    print('\n--- Проверка перемещения (Moveable) ---')
    archer_1.move(3, 5)
    mobile_home.move(1, 2)

    print('\n--- Проверка боя (Attacker) ---')
    archer_1.attack(archer_2)
    fort.attack(archer_2)

    print('\n--- Попытка действия погибшим юнитом ---')
    archer_2.move(5, 5)
    archer_2.attack(archer_1)


if __name__ == '__main__':
    main()
