from langchain_ollama import OllamaLLM
from app.core.config import settings
from app.core.logger import get_logger

logger = get_logger()

class LocalLLM:
    def __init__(self):
        logger.info("Iniciando modelo LLM...")
        self.model = OllamaLLM(
            model=settings.llm_model,
            num_ctx=2048,
            num_predict=300,
            temperature=0,
            )
       
        
    def generate(self, prompt: str):
        logger.info("Gerando resposta do LLM...")
        response = self.model.invoke(prompt)
        return response