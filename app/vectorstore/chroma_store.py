from langchain_chroma import Chroma
from langchain_core.documents import Document
from app.vectorstore.embeddings import EmbeddingModel
from app.core.config import settings
from app.core.logger import get_logger

logger = get_logger()

class ChromaStore:
    def __init__(self):
        logger.info("Initializing ChromaStore...")
        
        self.embedding_model = EmbeddingModel()
        
        self.vectorstore = Chroma(
          persist_directory=settings.vector_db_dir,
          embedding_function=self.embedding_model.model
        )
        
    def add_documents(self, chunks: list):
        logger.info("Adicionando documentos ao banco vetorial...")
        
        documents = []
        
        for chunk in chunks:
          documents.append(
            Document(
              page_content=chunk["content"],
              metadata={"page": chunk["page"]}
            )
          )
          
        self.vectorstore.add_documents(documents)
        
        
        logger.info("Documentos adicionados e banco vetorial persistido com sucesso.")
        
        