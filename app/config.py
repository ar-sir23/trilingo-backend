from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://trilingo_user:trilingo_pass@localhost:5432/trilingo_db")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "trilingo-secret-key-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080

    class Config:
        env_file = ".env"
        extra = "allow"

settings = Settings()
