class Settings:
    DATABASE_URL = "mysql+pymysql://root:Root123@localhost:3306/visitor_management"

    SECRET_KEY = "visitor_management_secret_key"

    ALGORITHM = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES = 60


settings = Settings()