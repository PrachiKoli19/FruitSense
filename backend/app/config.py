from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./fruitsense.db"
    DEFAULT_VENDOR_ID: int = 1
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
