import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "XtraPipex_strecklista"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./vending.db")
    SECRET_KEY: str = os.getenv("SECRET_KEY")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

    if not SECRET_KEY:
        raise ValueError("No SECRET_KEY set for fastapi application")

settings = Settings()