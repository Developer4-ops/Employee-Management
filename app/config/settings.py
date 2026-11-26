from pydantic_settings import BaseSettings
#All the files use this to access the .env file.
#if any chnages occurs we chnage in .env and config reads that and share to all other files 

class Settings(BaseSettings):
    APP_NAME:str
    APP_VERSION:str
    DEBUG:bool
    ENVIRONMENT:str
    DATABASE_URL:str
    API_KEY:str
    SECRET_KEY:str
    ALGORITHM:str
    ACCESS_TOKEN_EXPIRE_MINUTES:int
    class Config:
        env_file=".env"


settings=Settings()    