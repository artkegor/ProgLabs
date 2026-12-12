from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Category, Product


def create_category(session: Session, name: str) -> Category:
    clean_name = name.strip()
    if not clean_name:
        raise ValueError('Название категории не может быть пустым')

    category = Category(name=clean_name)
    session.add(category)
    try:
        session.commit()
    except IntegrityError as exc:
        session.rollback()
        raise ValueError(f'Категория "{clean_name}" уже существует') from exc
    session.refresh(category)
    return category


def create_product(session: Session, name: str, price: float, category: Category) -> Product:
    clean_name = name.strip()
    if not clean_name:
        raise ValueError('Название товара не может быть пустым')
    if price < 0:
        raise ValueError('Цена товара не может быть отрицательной')

    product = Product(name=clean_name, price=price, category=category)
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def get_products_by_category(session: Session, category_id: int) -> list[Product]:
    stmt = select(Product).where(Product.category_id == category_id)
    return list(session.scalars(stmt).all())


def update_product_category(session: Session, product_id: int, new_category: Category) -> Product:
    product = session.get(Product, product_id)
    if product is None:
        raise ValueError(f'Товар с id={product_id} не найден')

    product.category = new_category
    session.commit()
    session.refresh(product)
    return product


def delete_category(session: Session, category_id: int) -> None:
    category = session.get(Category, category_id)
    if category is None:
        raise ValueError(f'Категория с id={category_id} не найдена')

    session.delete(category)
    session.commit()
