from langchain_ollama import OllamaEmbeddings
from app.core.config import settings
from app.core.logger import get_logger

logger = get_logger()

class EmbeddingModel:
    def __init__(self):
        logger.info("Initializing Ollama Embeddings...")
        self.model = OllamaEmbeddings(
            model=settings.embedding_model,
        )
        
    def embed_text(self, text: str) -> list:
      logger.info("Gerando embedding para text...")
      embedding = self.model.embed_query(text)
      return embedding