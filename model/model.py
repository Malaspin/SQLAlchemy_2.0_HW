from decimal import Decimal
from datetime import datetime
import sqlalchemy as sql
import sqlalchemy.orm as sqo

class Base(sqo.DeclarativeBase):
    pass

class Publisher(Base):
    __tablename__ = 'publisher'
    id: sqo.Mapped[int] = sqo.mapped_column(primary_key=True)
    name: sqo.Mapped[str] = sqo.mapped_column(sql.String(255), nullable=False)
    books: sqo.Mapped[list['Book']] = sqo.relationship('Book', back_populates='publisher')

class Book(Base):
    __tablename__ = 'book'
    id: sqo.Mapped[int] = sqo.mapped_column(primary_key=True)
    title: sqo.Mapped[str] = sqo.mapped_column(sql.String(255),unique=True, nullable=False)
    id_publisher: sqo.Mapped[int] = sqo.mapped_column(sql.ForeignKey('publisher.id'), nullable=False)
    publisher: sqo.Mapped['Publisher'] = sqo.relationship('Publisher', back_populates='books')
    stocks: sqo.Mapped[list['Stock']] = sqo.relationship('Stock', back_populates='book')

class Stock(Base):
    __tablename__ = 'stock'
    id: sqo.Mapped[int] = sqo.mapped_column(primary_key=True)
    id_book: sqo.Mapped[int] = sqo.mapped_column(sql.ForeignKey('book.id'), nullable=False)
    id_shop: sqo.Mapped[int] = sqo.mapped_column(sql.ForeignKey('shop.id'), nullable=False)
    count: sqo.Mapped[int] = sqo.mapped_column(nullable=False)
    book: sqo.Mapped['Book'] = sqo.relationship('Book', back_populates='stocks')
    shop: sqo.Mapped['Shop'] = sqo.relationship('Shop', back_populates='stocks')
    sales: sqo.Mapped[list['Sale']] = sqo.relationship('Sale', back_populates='stock')

class Shop(Base):
    __tablename__ = 'shop'
    id: sqo.Mapped[int] = sqo.mapped_column(primary_key=True)
    name: sqo.Mapped[str] = sqo.mapped_column(sql.String(255), unique=True, nullable=False)
    stocks: sqo.Mapped[list['Stock']] = sqo.relationship('Stock', back_populates='shop')

class Sale(Base):
    __tablename__ = 'sale'
    id: sqo.Mapped[int] = sqo.mapped_column(primary_key=True)
    price: sqo.Mapped[Decimal] = sqo.mapped_column(sql.Numeric, nullable=False)
    date_sale: sqo.Mapped[datetime] = sqo.mapped_column(sql.DateTime(timezone=True), nullable=False)
    id_stock: sqo.Mapped[int] = sqo.mapped_column(sql.ForeignKey('stock.id'), nullable=False)
    count: sqo.Mapped[int] = sqo.mapped_column(nullable=False)
    stock: sqo.Mapped['Stock'] = sqo.relationship('Stock', back_populates='sales')
