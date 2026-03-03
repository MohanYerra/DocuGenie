[![CI](https://img.shields.io/badge/CI-GitHub_Actions-blue)](#) [![Docker](https://img.shields.io/badge/Docker-ready-2496ED)](#) [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](#)


            # DocuGenie — Multi‑Source Enterprise Knowledge AI Agent

            **DocuGenie** answers enterprise questions by combining:
            - 🔎 **RAG** over your docs indexed in **Pinecone**
            - 🧰 **Live data** fetched from **Amazon DocumentDB** (MongoDB‑compatible)
            - 🧠 **LangChain + LangGraph** (routing & reasoning)

            ## ✨ Demo Use Cases
            - “Summarize Q4 incidents; include top 3 root causes from tickets (DocumentDB) and cite related runbooks (RAG).”
            - “Show last week’s high-priority bugs by service; add remediation steps from docs.”

            ## 🧱 Tech Stack
            - **LangChain** (retrievers, prompts) + **LangGraph** (state machine routing)
            - **Pinecone** (vector DB, serverless index)
            - **AWS DocumentDB** via **PyMongo**
            - **FastAPI** backend + **Streamlit** UI
            - **OpenAI / Azure OpenAI** embeddings + chat model (configurable)

            ## 🗺️ Architecture
            See [`docs/arch.mmd`](docs/arch.mmd) for Mermaid source.

            ```mermaid
            flowchart LR
              subgraph Client
                A[Streamlit UI] -->|/chat POST| B
              end

              subgraph Server[FastAPI Service]
                B[Chat Endpoint] --> C[LangGraph Workflow]
                C --> D{RAG Node}
                C --> E{DocumentDB Node}
              end

              subgraph RAG
                D --> F[LangChain Retriever]
                F --> G[Pinecone Vector DB]
              end

              subgraph LiveData
                E --> H[(AWS DocumentDB
MongoDB-compatible)]
              end

              C --> I[LLM (OpenAI/Azure)]
              I --> C
            ```

            ## ⚙️ Environment
            Copy `.env.example` to `.env` and fill values:
            ```env
            OPENAI_API_KEY=...
            AZURE_OPENAI_API_KEY=...
            AZURE_OPENAI_ENDPOINT=...
            AZURE_OPENAI_API_VERSION=2024-10-21
            LLM_PROVIDER=openai           # openai|azure
            EMBED_MODEL=text-embedding-3-large
            CHAT_MODEL=gpt-4o-mini
            PINECONE_API_KEY=...
            PINECONE_INDEX=docugenie-index
            PINECONE_CLOUD=aws
            PINECONE_REGION=us-east-1
            DOCUMENTDB_URI=mongodb://user:pass@host:27017/?tls=true&retryWrites=false
            DOCUMENTDB_DB=enterprise
            API_URL=http://localhost:8000/chat
            ```

            ## 📥 Ingest Content to Pinecone
            ```bash
            pip install -r requirements.txt
            python -m src.ingest ./sample_docs
            ```

            ## 💬 Run Locally
            ```bash
            # API
            uvicorn api.main:app --reload --port 8000

            # UI (in another terminal)
            streamlit run ui/app.py
            ```
            Open: http://localhost:8501

            ## 🐳 Docker
            ```bash
            docker build -t docugenie .
            docker run --env-file .env -p 8000:8000 -p 8501:8501 docugenie
            ```

            ## 🚀 Deploy (Render)
            Use `render.yaml` (Docker) to create a Web Service; health check `/healthz`.

            ## 🧭 Reasoning with LangGraph
            DocuGenie uses a LangGraph **StateGraph** to route questions to **RAG** or **DocumentDB** nodes, then finalizes a response with **citations**.

            ## 🧪 Tests
            ```bash
            pytest -q
            ```

            ## 📄 License
            MIT
