# 🧠 RAG CLI — Local Intelligence, Zero Cloud Dependency

> Sistema de **Retrieval-Augmented Generation (RAG)** 100% local, construído com arquitetura limpa e modular. Processa documentos PDF, vetoriza o conteúdo e responde perguntas com precisão usando modelos de linguagem rodando inteiramente na sua máquina.

---

## 🚀 Visão Geral

A maioria das soluções RAG depende de APIs externas, envio de dados sensíveis para terceiros e custos por token. Este projeto resolve isso:

- **Privacidade total** — nenhum dado sai da sua máquina
- **Custo zero** — sem chamadas para OpenAI, Anthropic ou similares
- **Controle completo** — cada componente é substituível e testável de forma isolada

---

## 🏗️ Arquitetura

```
rag_resume/
│
├── app/
│   ├── core/              # Configuração centralizada e logger
│   ├── ingestion/         # Pipeline PDF → chunks → vetores
│   ├── vectorstore/       # Persistência com ChromaDB
│   ├── rag/               # Pipeline RAG (retriever + LLM)
│   └── cli/               # Interface de linha de comando
│
├── data/
│   ├── raw/               # PDFs originais
│   └── vectorstore/       # Banco vetorial persistido em disco
│
├── .env
├── main.py
└── requirements.txt
```

### Decisões Arquiteturais

| Decisão | Escolha | Motivo |
|---|---|---|
| Interface | CLI pura | Sem overhead de servidor, fácil de automatizar |
| Indexação | Separada da consulta | Não reindexar a cada pergunta |
| Persistência | ChromaDB local | Banco vetorial leve, sem dependência externa |
| Embeddings | `nomic-embed-text` via Ollama | Leve, rápido, alta qualidade semântica |
| LLM | `mistral:7b-instruct` via Ollama | Equilíbrio ideal entre performance e qualidade |
| Orquestração | LangChain | Abstração madura com componentes intercambiáveis |

---

## ⚙️ Stack Técnica

| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3.11+ |
| Orquestração RAG | LangChain |
| Banco Vetorial | ChromaDB |
| Runtime LLM | Ollama |
| Modelo de Geração | mistral:7b-instruct |
| Modelo de Embedding | nomic-embed-text |
| Leitura de PDF | PyPDF |
| Configuração | pydantic-settings |
| Logging | Loguru |

---

## 🔄 Pipeline

```
PDF
 └─► Extração de texto (PyPDF)
      └─► Chunking (RecursiveCharacterTextSplitter)
           └─► Embedding (nomic-embed-text)
                └─► Armazenamento (ChromaDB)

Pergunta do usuário
 └─► Embedding da query
      └─► Similarity Search (top_k chunks)
           └─► Construção do contexto
                └─► Prompt estruturado (Mistral format)
                     └─► LLM (mistral:7b-instruct)
                          └─► Resposta
```

---

## 🖥️ Como Usar

### Pré-requisitos

```bash
# Instalar Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Baixar os modelos
ollama pull mistral:7b-instruct
ollama pull nomic-embed-text
```

### Instalação

```bash
git clone https://github.com/RodrigoLomardo/rag-resume.git
cd rag-resume

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### Configuração

```bash
# .env
LLM_MODEL=mistral:7b-instruct
EMBEDDING_MODEL=nomic-embed-text
VECTORSTORE_DIR=./data/vectorstore
```

### Uso

```bash
# Indexar um PDF
python main.py ingest caminho/do/documento.pdf

# Fazer uma pergunta direta
python main.py ask "Qual é o prazo de entrega?"

# Modo interativo (chat contínuo)
python main.py chat
```

---

## 🧪 Metodologia de Desenvolvimento

O projeto foi construído seguindo validação incremental por componente:

```
Implementar → Testar isoladamente → Validar saída → Avançar
```

Nenhuma fase avança sem o critério da anterior estar satisfeito. Isso garante rastreabilidade de bugs e confiança em cada camada do sistema.

---

## 📋 Critérios de Qualidade

- [x] Indexação funcional e persistente
- [x] Recuperação semanticamente relevante
- [x] Respostas fundamentadas no contexto do documento
- [x] CLI estável com modos direto e interativo
- [x] Arquitetura modular — cada componente substituível
- [x] Sem lógica misturada entre camadas
- [x] Logging estruturado com rastreabilidade completa

---






<div align="center">
  <sub>Construído com Python · LangChain · ChromaDB · Ollama</sub>
</div>