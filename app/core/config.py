from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url:str
    redis_url:str
    kafka_bootstrap_servers:str
    kafka_topic:str
    kafka_group_id:str

settings = Settings()