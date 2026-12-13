from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    httpx_timeout: float = Field(default=5.0, gt=0, allow_inf_nan=False)


settings = Settings()
