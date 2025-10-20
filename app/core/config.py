from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    app_name: str = "Ecommerce Backend"
    debug: bool = True
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    class Config:
        env_file = ".env"   # đọc biến môi trường từ file .env

settings = Settings()
if __name__ == "__main__":
    print("✅ Loaded config:", settings.database_url)