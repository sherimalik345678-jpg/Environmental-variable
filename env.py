from fastapi import FastAPI
from pydantic_settings import BaseSettings

app = FastAPI()


class Settings(BaseSettings):
    app_name: str = "My FastAPI Application"
    admin_email: str
    database_url: str

    class Config:
        env_file = ".env"


settings = Settings()


@app.get("/")
def home():
    return {
        "Application Name": settings.app_name,
        "Admin Email": settings.admin_email,
        "Database URL": settings.database_url
    }