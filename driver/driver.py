import pydantic.v1 as pdv
import sqlalchemy as sql
import sqlalchemy.ext.asyncio as sqa
import urllib.parse as up

class Settings(pdv.BaseSettings):
    DB_HOST: str
    DB_PORT: int
    DB_LOGIN: str
    DB_PASSWORD: str
    DB_NAME: str

    class Config:
        env_file = '.env'

settings = Settings()

password = up.quote_plus(settings.DB_PASSWORD)

DATABASE_URL_ASYNC = (
    f'postgresql+asyncpg://{settings.DB_LOGIN}:{password}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}'
)

async_engine = sqa.create_async_engine(DATABASE_URL_ASYNC)

DATABASE_URL_SYNC = (
    f'postgresql+psycopg2://{settings.DB_LOGIN}:{password}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}'
)

engine = sql.create_engine(DATABASE_URL_SYNC)


