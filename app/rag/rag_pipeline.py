from app.rag.retriever import VectorRetriever
from app.rag.llm import LocalLLM
from app.rag.prompt_builder import PromptBuilder
from app.core.logger import get_logger

logger = get_logger()

class RAGPipeline:
    def __init__(self):
        self.retriever = VectorRetriever(top_k=3)
        self.llm = LocalLLM()
        
        
    def ask(self, question: str) -> str:
        logger.info("Iniciando pipeline RAG...")
        
        context = self.retriever.retrieve(question)
        
        prompt = PromptBuilder.build(context, question)
        
        response = self.llm.generate(prompt)
        
        return response