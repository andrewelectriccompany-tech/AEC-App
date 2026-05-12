import os


def _as_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.lower() in {'1', 'true', 'yes', 'on'}


class Settings:
    jwt_secret_key: str
    jwt_algorithm: str = 'HS256'
    access_token_minutes: int = 60
    database_url: str
    allow_dev_token_issuer: bool

    def __init__(self) -> None:
        env = os.getenv('APP_ENV', 'dev')
        default_secret = 'change-me-to-a-very-long-dev-secret-key-32-plus-bytes'
        self.jwt_secret_key = os.getenv('JWT_SECRET_KEY', default_secret)
        if len(self.jwt_secret_key) < 32:
            raise RuntimeError('JWT_SECRET_KEY must be at least 32 characters')
        if env != 'test' and self.jwt_secret_key == default_secret:
            raise RuntimeError('JWT_SECRET_KEY must be set explicitly outside test env')

        self.database_url = os.getenv('DATABASE_URL', 'sqlite:///./aec_app.db')
        self.allow_dev_token_issuer = _as_bool(
            os.getenv('ALLOW_DEV_TOKEN_ISSUER'),
            default=(env == 'dev'),
        )


settings = Settings()
