from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    APP_NAME: str
    APP_VERSION: str
    GOOGLE_API_KEY: str

    class Config(SettingsConfigDict):
        env_file = ".env"
        env_file_encoding = "utf-8"

def get_settings():
    return Settings()
