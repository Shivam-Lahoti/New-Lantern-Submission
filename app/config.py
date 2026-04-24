from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "Relevant Priors API"
    app_version: str = "1.0.0"
    log_level: str = "INFO"


settings = Settings()