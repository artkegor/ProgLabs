from sqlalchemy import ForeignKey, String, create_engine, event
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker


class Base(DeclarativeBase):
    pass


class Category(Base):
    __tablename__ = 'categories'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)

    products: Mapped[list['Product']] = relationship(
        back_populates='category',
        cascade='all, delete-orphan',
    )

    def __repr__(self) -> str:
        return f'Category(id={self.id}, name={self.name!r})'


class Product(Base):
    __tablename__ = 'products'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(150))
    price: Mapped[float]
    category_id: Mapped[int] = mapped_column(ForeignKey('categories.id', ondelete='CASCADE'))

    category: Mapped['Category'] = relationship(back_populates='products')

    def __repr__(self) -> str:
        return (
            f'Product(id={self.id}, name={self.name!r}, '
            f'price={self.price}, category_id={self.category_id})'
        )


engine = create_engine('sqlite:///:memory:')


@event.listens_for(engine, 'connect')
def set_sqlite_pragma(dbapi_connection, connection_record) -> None:
    cursor = dbapi_connection.cursor()
    cursor.execute('PRAGMA foreign_keys=ON')
    cursor.close()


SessionLocal = sessionmaker(bind=engine)


def init_db() -> None:
    Base.metadata.create_all(engine)
