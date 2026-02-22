from pypdf import PdfReader
from pathlib import Path
from app.core.logger import get_logger

logger = get_logger()


class PDFLoader:
  def __init__(self, file_path: str):
    self.file_path = Path(file_path)
    
    if not self.file_path.exists():
      raise FileNotFoundError(f"Arquivo nao encontrado: {self.file_path}")
    
  def load(self) -> list:
    logger.info(f"Lendo PDF: {self.file_path}")
    
    reader = PdfReader(self.file_path)
    documents = []
    
    for page_number, page in enumerate(reader.pages):
      text = page.extract_text()
      
      if text:
        documents.append({
          "page": page_number + 1,
          "content": text
          
        })
        
    logger.info(f"{len(documents)} paginas extraidas com texto")
    return documents