from dotenv import dotenv_values

settings = dotenv_values()
DATABASE_URL = settings.get("DATABASE_URL") or "sqlite:///./telecom.db"
SECRET_KEY = settings.get("SECRET_KEY") or ""
ACCESS_TOKEN_EXPIRE_MINUTES = 30
