from DataBaseAPI import api_db as apidb
import asyncio

if __name__ == '__main__':

    db = apidb.DataBaseAPI()
    # db.create_table()

    async def main():
        # await db._async_input_publisher(prompt='Write id and name autor')
        # result = await db.read_json()
        # await db.add_data(result)
        await db.find_publisher_info()

    asyncio.run(main())