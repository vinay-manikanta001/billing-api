from pydantic_settings import BaseSettings,SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    APP_NAME : str
    APP_VERSION : str
    DEBUG:bool = True
    API_V1_PREFIX: str = "/api/v1"
    SECRET_KEY : str
    ACCESS_TOKEN_EXPIRE_MINUTES:int = 30
    POSTGRES_DB:str
    POSTGRES_USER:str
    POSTGRES_PASSWORD:str
    JWT_SECRET_KEY: str
    JWT_ALGORITHM:str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES:int = 30
    MAIL_USERNAME:str
    MAIL_PASSWORD:str
    MAIL_SERVER:str
    MAIL_PORT:int
    BASE_URL: str = "http://localhost:8000"

    @property
    def DATABASE_URL(self) -> URL:
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD,
            host="localhost",
            port=5434,
            database=self.POSTGRES_DB,

        )


    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

settings = Settings()

