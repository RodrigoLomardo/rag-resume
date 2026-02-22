from app.rag.rag_pipeline import RAGPipeline

def main():
    rag = RAGPipeline()

    question = "O que nosso documento fornece a quem esta acessando?"

    answer = rag.ask(question)

    print("\nResposta:\n")
    print(answer)


if __name__ == "__main__":
    main()