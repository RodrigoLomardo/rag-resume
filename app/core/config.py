from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseSettings):
  
    llm_model: str = os.getenv("LLM_MODEL")
    embedding_model: str = os.getenv("EMBEDDING_MODEL")
    vector_db_dir: str = os.getenv("VECTOR_DB_DIR")
    
    
settings = Settings()