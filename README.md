# Oncology RAG App

An open-source, local-first Retrieval-Augmented Generation (RAG) app for oncology and medical question answering.

This project combines:

- **Meditron-7B** for local LLM inference
- **PubMedBERT embeddings** for medical semantic search
- **Qdrant** as the vector database
- **LangChain** for retrieval orchestration
- **FastAPI** for the web app and API

The app is designed to run on your local machine using CPU resources and a local GGUF model file.

## Highlights

- Local medical QA with no external API dependency
- PDF ingestion from the `Data/` folder
- Chunking and embedding of medical documents
- Retrieval-grounded answers with source context
- Simple browser UI for interactive querying

## Project Structure

- `ingest.py` - loads PDFs, chunks text, creates embeddings, and stores them in Qdrant
- `retriever.py` - tests similarity search against the Qdrant collection
- `rag.py` - FastAPI application that serves the UI and answer endpoint
- `templates/index.html` - frontend chat interface
- `requirements.txt` - Python dependencies
- `Data/` - source oncology PDFs to index
- `models/meditron-7b.Q4_K_M.gguf` - local Meditron model file

## How It Works

1. PDFs are loaded from `Data/`.
2. Documents are split into overlapping chunks.
3. Each chunk is embedded with `neuml/pubmedbert-base-embeddings`.
4. Embeddings are stored in a Qdrant collection named `vector_database`.
5. A user query is embedded and matched against the most relevant chunks.
6. Retrieved context is passed to Meditron-7B to generate a grounded answer.
7. The API returns the answer, source text, and source document metadata.

## Requirements

- Python 3.13 or compatible environment
- Qdrant running locally on port `6333`
- The Meditron GGUF model available at `models/meditron-7b.Q4_K_M.gguf`

## Setup

### 1. Open the project

```bash
cd "Oncology RAG"
```

### 2. Activate the virtual environment

```bash
source rag_env/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start Qdrant

Run Qdrant in Docker:

```bash
docker run -p 6333:6333 -p 6334:6334 qdrant/qdrant
```

Keep this container running while you ingest documents and use the app.

### 5. Add source documents

Place oncology or medical PDFs inside the `Data/` directory.

### 6. Build the vector database

```bash
python ingest.py
```

This script loads the PDFs, splits them into chunks, and writes embeddings to Qdrant.

### 7. Test retrieval

```bash
python retriever.py
```

This prints the top matching chunks and similarity scores for a sample query.

### 8. Run the web app

```bash
uvicorn rag:app --host 0.0.0.0 --port 8000 --reload
```

Then open:

```text
http://127.0.0.1:8000
```

## API

### `GET /`

Returns the HTML chat interface.

### `POST /get_response`

Accepts a form field named `query` and returns JSON in the following shape:

```json
{
	"answer": "...",
	"source_document": "...",
	"doc": "..."
}
```

## UI

The frontend is a simple Bootstrap-based chat page in `templates/index.html`.

It sends the user query to `/get_response` and renders:

- the generated answer
- the retrieved source context
- the source document name

## Troubleshooting

- **Qdrant connection issues**: Make sure the Docker container is running and port `6333` is exposed.
- **Model load errors**: Confirm the GGUF file exists at `models/meditron-7b.Q4_K_M.gguf`.
- **Poor retrieval quality**: Add cleaner PDFs, re-run `ingest.py`, and verify the documents contain selectable text.
- **Slow responses**: This app runs locally on CPU, so generation speed depends on your hardware.

## Notes

- The embedding model used in the code is `neuml/pubmedbert-base-embeddings`.
- The vector store collection name is `vector_database`.
- The app is intended for research and educational use, not clinical decision-making.

## For the tutorial

This project is a good example of a local medical RAG workflow for demonstrating:

- Meditron-7B medical LLM usage
- PubMedBERT-based semantic search
- Qdrant-backed retrieval
- FastAPI-driven question answering

## Disclaimer

This application is not a substitute for professional medical advice, diagnosis, or treatment.
