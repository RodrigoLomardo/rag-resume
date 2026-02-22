from langchain_chroma import Chroma
from app.vectorstore.embeddings import EmbeddingModel
from app.core.config import settings
from app.core.logger import get_logger

logger = get_logger()

class VectorRetriever:
    def __init__(self, top_k: int = 3):
        logger.info("Inicializando Retriever...")
        
        self.embedding_model = EmbeddingModel()
        
        self.vectorstore = Chroma(
          persist_directory=settings.vector_db_dir,
          embedding_function=self.embedding_model.model
        )
        
        self.top_k = top_k
      
    def retrieve(self, query: str):
        logger.info(f"Buscando contexto para: {query}")
        
        results = self.vectorstore.similarity_search(
            query,
            k=self.top_k
        )
        
        
        return results
 
 
            