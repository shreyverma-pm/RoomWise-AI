from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "RoomWise AI"
    debug: bool = True
    database_url: str = "sqlite:///../database/catalog.db"
    cors_origins: list[str] = ["http://localhost:5173"]

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
