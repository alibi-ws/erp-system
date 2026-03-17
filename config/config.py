from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://postgres:123@localhost:5432/vali"
    secret_key: str = "sample-secret-key"
    algorithm: str = "HS256"
    access_token_expire_minutes: float = 720
    request_rate_limit: int = 100
    default_user_creation_password: str = "123"
    # order_expiration_time: int = 1
    # worker_expire_interval: int = 1


settings = Settings()