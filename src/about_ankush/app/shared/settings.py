import logging

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        validate_default=True,
        strict=True,
        env_ignore_empty=False,
        case_sensitive=False,
        extra="ignore",

    )

    # Prefix URL for the API "api/custom/url"
    api_prefix_url: str
    irpm_public_key: str
    irpm_issuer: str
    irpm_audience: str

settings = Settings() # type: ignore
