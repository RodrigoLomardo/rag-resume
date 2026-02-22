

class PromptBuilder:
    @staticmethod
    def build(context_chunks: list, question: str) -> str:
        context_text = "\n\n".join(
            [doc.page_content for doc in context_chunks]
        )

        prompt = f"""
      Você é um assistente que responde perguntas com base exclusivamente no contexto fornecido.

Contexto:
{context_text}

Pergunta:
{question}

Instruções:
- Responda apenas com base no contexto acima.
- Se a resposta não estiver no contexto, diga que a informação não está disponível.
- Seja claro e objetivo.
      """

        return prompt
