import pydantic as pd

class Publisher(pd.BaseModel):
    id: int
    name: str

class Book(pd.BaseModel):
    id: int
    title: str
    id_publisher: int

class Stock(pd.BaseModel):
    id: int
    id_book: int
    id_shop: int
    count: int

class Shop(pd.BaseModel):
    id: int
    name: str

class Sale(pd.BaseModel):
    id: int
    price: float
    data_sale: int
    id_stock: int
    count: int