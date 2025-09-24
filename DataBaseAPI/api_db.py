from driver import driver as dr
from model import model as mdl
import sqlalchemy.orm as sqlo
import sqlalchemy as sql
import sqlalchemy.ext.asyncio as sqa
import asyncio
import json
import os
from datetime import datetime

class DataBaseAPI():

    __async_sessionmaker = sqa.async_sessionmaker(
        dr.async_engine,
        class_=sqa.AsyncSession,
        expire_on_commit=True,

    )

    __sessionmaker = sqlo.sessionmaker(
        dr.engine,
        class_= sqlo.Session
    )

    def __init__(self):
        self.publisher_id = None
        self.publisher_name = None
        self.respons_db = None

    def create_table(self):
        mdl.Base.metadata.drop_all(dr.engine)
        mdl.Base.metadata.create_all(dr.engine)

    async def _async_input_publisher(self, id=None, name=None, skip_arg=set(), prompt=None) -> str:
        if prompt:
            print(prompt)
        if 'id' not in skip_arg:
            id = id if id is not None else await asyncio.to_thread(input, 'Введите ID автора: ')
        if 'name' not in skip_arg:
            name = name if name is not None else await asyncio.to_thread(input, 'Введите Имя автора: ')
            self.publisher_name = name.lower()
        try:
            self.publisher_id = int(id)
        except:
            print('Некорректный ID')

    async def _async_input_data_file(self, prompt=None) -> str:
        if prompt:
            print(prompt)
        directory = await asyncio.to_thread(input, 'Введите директорию проекта в которой лежит файл: ')
        name_file = await asyncio.to_thread(input, 'Введите имя файла: ')
        return directory, name_file


    async def read_json(self):
        directory, name_file = await self._async_input_data_file(prompt='Введите адрес и имя файла с данными: ')
        pwd = os.getcwd()
        file_adress = os.path.join(pwd, directory, name_file)
        def _sync_read():
            with open(file_adress, 'r', encoding='utf-8') as file:
                return json.load(file)
        data = await asyncio.to_thread(_sync_read)
        return data

    async def add_data(self, data):
        for d in data:
            if d['model'] == 'publisher':
                publisher = mdl.Publisher(**d['fields'])
                async with self.__async_sessionmaker() as conn:
                    conn.add(publisher)
                    await conn.commit()
            elif d['model'] == 'book':
                book = mdl.Book(**d['fields'])
                async with self.__async_sessionmaker() as conn:
                    conn.add(book)
                    await conn.commit()
            elif d['model'] == 'stock':
                stock = mdl.Stock(**d['fields'])
                async with self.__async_sessionmaker() as conn:
                    conn.add(stock)
                    await conn.commit()
            elif d['model'] == 'shop':
                shop = mdl.Shop(**d['fields'])
                async with self.__async_sessionmaker() as conn:
                    conn.add(shop)
                    await conn.commit()
            elif d['model'] == 'sale':
                data = d['fields']
                data['date_sale'] = datetime.fromisoformat(data['date_sale'].replace('Z', '+00:00'))
                sale = mdl.Sale(**data)
                async with self.__async_sessionmaker() as conn:
                    conn.add(sale)
                    await conn.commit()

    async def find_publisher_info(self):
        await self._async_input_publisher()
        async with self.__async_sessionmaker() as session:
            stmt = (
                sql.select(mdl.Book)
                .join(mdl.Book.publisher)
                .options(sqlo.joinedload(mdl.Book.stocks).joinedload(mdl.Stock.sales),
                         sqlo.joinedload(mdl.Book.stocks)
                         .joinedload(mdl.Stock.shop))
                .where((mdl.Publisher.id == self.publisher_id) | (mdl.Publisher.name == self.publisher_name)))

            res = await session.scalars(stmt)
            result = res.unique().all()
            for book in result:
                data = [(stock.shop.name, sale.price, sale.date_sale) for stock in book.stocks for sale in stock.sales]
                shop, price, date = zip(*data) if data else ([],[],[])
                for sh, pr, dt in zip(shop, price, date):
                    print(f'{book.title:<50} | {sh:<15} | {float(pr):<7.2f} | {dt.strftime('%d-%m-%Y')}')