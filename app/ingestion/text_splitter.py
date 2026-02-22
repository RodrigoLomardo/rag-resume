from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.core.logger import get_logger

logger = get_logger()


class TextChunker:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 150):
      self.splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
      
    def split(self, documents: list) -> list:
      logger.info(f"Iniciando chuncking do texto...")
      
      chunks = []
      
      for doc in documents:
        page = doc["page"]
        content = doc["content"]
        
        split_texts = self.splitter.split_text(content)
        
        for chunk in split_texts:
          chunks.append({
            "page": page,
            "content": chunk
          })
          
      logger.info(f"Chuncking concluído. Total de chunks gerados: {len(chunks)}")
      return chunks
        