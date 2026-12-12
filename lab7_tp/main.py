from sqlalchemy import select

from crud import (
    create_category,
    create_product,
    delete_category,
    get_products_by_category,
    update_product_category,
)
from models import Product, SessionLocal, init_db


def main() -> None:
    init_db()

    with SessionLocal() as session:
        electronics = create_category(session, 'Электроника')
        accessories = create_category(session, 'Аксессуары')

        create_product(session, 'Ноутбук', 85000.0, electronics)
        mouse = create_product(session, 'Беспроводная мышь', 2500.0, electronics)
        create_product(session, 'Рюкзак для ноутбука', 4200.0, accessories)

        print('Электроника:', get_products_by_category(session, electronics.id))
        print('Аксессуары:', get_products_by_category(session, accessories.id))

        update_product_category(session, mouse.id, accessories)
        print('\nПосле переноса мыши в аксессуары:')
        print('Электроника:', get_products_by_category(session, electronics.id))
        print('Аксессуары:', get_products_by_category(session, accessories.id))

        delete_category(session, accessories.id)
        remaining = list(session.scalars(select(Product)).all())
        print('\nОставшиеся товары после удаления категории "Аксессуары":', remaining)


if __name__ == '__main__':
    main()
