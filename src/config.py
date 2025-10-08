from pathlib import Path
from pydantic import BaseModel
from pydantic_settings import BaseSettings


BASE_DIR = Path(__file__).parent.parent

class AuthData(BaseModel):

    private_key: Path = BASE_DIR /"src"/"auth"/"tokens"/"private_key.pem"
    public_key: Path = BASE_DIR /"src"/"auth"/"tokens"/"public_key.pem"
    algorithm: str = "RS256"
    days: int = 31

class EnvData(BaseSettings):

    db_url: str
    db_url_async: str

    class Config:
        env_file = ".env"

class Settings(BaseModel):

    env_data: EnvData = EnvData()
    auth_data: AuthData = AuthData()

config = Settings()