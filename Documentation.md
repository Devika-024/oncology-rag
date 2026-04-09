# Oncology RAG App (Meditron-7B Medical LLM)

Dive into the future of medical technology with this **Oncology RAG** project, powered by **Meditron-7B**, an open-source medical Large Language Model.

This app runs fully **local on CPU** and combines:
- **Meditron-7B (GGUF)** for answer generation
- **PubMedBERT embeddings** for medical semantic understanding
- **Qdrant** for vector search
- **LangChain** for retrieval orchestration
- **FastAPI + Jinja2** for a simple chat UI

---

## Why this project

`Meditron-7B` is a 7B medical model adapted from Llama-2-7B and further trained on medical corpora (including PubMed-style data and medical guidance text). In this app, it is used in a Retrieval-Augmented Generation (RAG) pipeline so answers are grounded in your own oncology PDFs.

### Key features

1. **PubMedBERT Embeddings**  
	Uses `neuml/pubmedbert-base-embeddings` to improve medical-text semantic search and retrieval quality.

2. **RAG Orchestration with LangChain**  
	Handles chunking, retrieval, prompting, and LLM answer generation.

3. **Qdrant Vector Database**  
	Stores document embeddings for fast top-k similarity search (runs in Docker).

4. **Local-first execution**  
	Inference runs on your local machine (CPU), no paid API dependency.

---

## Project structure

Oncology RAG /
├── ingest.py                # Loads PDFs, chunks text, creates embeddings, pushes to Qdrant
├── retriever.py             # Tests retrieval with similarity search
├── rag.py                   # FastAPI app with RAG QA endpoint
├── requirements.txt         # Python dependencies
├── templates/
│   └── index.html           # Frontend chat UI
├── static/                  # Static assets (if any)
├── Data/                    # Source PDFs for ingestion
└── models/
	 └── meditron-7b.Q4_K_M.gguf

---

## Tech stack

- **Python 3.13** (venv present in `rag_env/`)
- **FastAPI / Uvicorn**
- **LangChain** + `langchain-community`
- **Sentence Transformers**
- **CTransformers** (GGUF model runtime)
- **Qdrant** (`qdrant-client`)
- **PyPDF** document loader

---

## Setup instructions

## 1) Open project

```bash
cd "Oncology RAG"
```

## 2) Activate virtual environment

```bash
source rag_env/bin/activate
```

## 3) Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 4) Start Qdrant (Docker)

```bash
docker run -p 6333:6333 -p 6334:6334 qdrant/qdrant
```

Keep this running while ingesting and serving the app.

## 5) Add your medical PDFs

Place oncology PDFs inside the `Data/` folder.

## 6) Ingest documents into vector DB

```bash
python ingest.py
```

Expected output:
- embedding model loads
- PDFs are chunked
- `vector_database` collection is created in Qdrant

## 7) (Optional) Validate retrieval

```bash
python retriever.py
```

This prints top matched chunks and similarity scores.

## 8) Run the app

```bash
uvicorn rag:app --host 0.0.0.0 --port 8000 --reload
```

Then open: http://127.0.0.1:8000

---

## How the RAG flow works

1. PDFs are loaded from `Data/`.
2. Text is split into chunks (`chunk_size=1000`, `chunk_overlap=100`).
3. Chunks are embedded with PubMedBERT.
4. Embeddings are stored in Qdrant collection `vector_database`.
5. User query is embedded and top-k context is retrieved.
6. Retrieved context + query are passed to Meditron-7B.
7. Answer + source snippet + source file metadata are returned.

---

## API endpoints

- `GET /` → Renders chat UI
- `POST /get_response` (form field: `query`) → Returns JSON:

```json
{
  "answer": "...",
  "source_document": "...",
  "doc": "..."
}
```

---

## Notes and recommendations

- Ensure the model file exists at `models/meditron-7b.Q4_K_M.gguf`.
- First response can be slower due to local model warm-up.
- CPU inference speed depends on your hardware threads and RAM.
- If retrieval quality is low, add more curated medical PDFs and re-run `ingest.py`.

---

## Troubleshooting

- **Qdrant connection errors**: Confirm Docker container is running and port `6333` is exposed.
- **Model load errors**: Verify GGUF model path and `ctransformers` installation.
- **No useful answers**: Re-ingest documents, check PDF quality (scanned vs selectable text), and verify collection creation.

---

## Audience

This project is ideal for:
- medical professionals exploring AI assistants
- AI/ML engineers building healthcare copilots
- learners interested in open-source, local-first medical RAG systems

---

## Disclaimer

This application is for **research and educational use only** and is **not a substitute for professional clinical judgment or medical advice**.
