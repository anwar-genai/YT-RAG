# YT-RAG

**YT-RAG** (YouTube Retrieval-Augmented Generation) is a FastAPI-based web application that allows you to ask questions about the content of any YouTube video using modern LLM and retrieval techniques.

## Features

- **Ask Questions About YouTube Videos:** Paste a YouTube URL and ask natural language questions. Get answers sourced from video transcripts.
- **Automatic Video Loading:** Uses LangChain's `YoutubeLoader` to retrieve and process video transcripts.
- **Retrieval-Augmented Generation:** Splits transcripts into chunks, creates embeddings, and performs context-aware retrieval using OpenAI and Chroma vector database.
- **FastAPI Backend:** Provides a REST API endpoint for submitting questions and retrieving answers.
- **Simple Web UI:** Includes a minimal HTML front-end for easy interaction.

## How It Works

1. **User submits a YouTube URL and question** via the front-end or directly to the `/ask` API endpoint.
2. **Transcript is loaded** using LangChain's `YoutubeLoader`.
3. **Transcript is split** into manageable chunks for processing.
4. **Embeddings are generated** and stored using Chroma vector store.
5. **RetrievalQA chain** powered by OpenAI's GPT-4o-mini model finds the most relevant transcript segments and generates an answer.
6. **Sources are returned** alongside the answer for transparency.

## API Endpoints

- `GET /`  
  Returns a simple status page.

- `POST /ask`  
  **Request Body:**  
  ```json
  {
    "url": "https://www.youtube.com/watch?v=...",
    "question": "What is this video about?"
  }
  ```
  **Response:**  
  ```json
  {
    "answer": "...",
    "sources": [
      {"start": 45, "text": "..."}
    ]
  }
  ```

## Requirements

- Python 3.8+
- [FastAPI](https://fastapi.tiangolo.com/)
- [LangChain](https://python.langchain.com/)
- [Chroma](https://docs.trychroma.com/)
- [OpenAI API Key](https://platform.openai.com/)

Install requirements (example):
```sh
pip install fastapi langchain chromadb openai uvicorn pydantic
```

## Usage

1. **Set your OpenAI API key** in your environment (e.g., `export OPENAI_API_KEY=...`).
2. **Run the API server:**
   ```sh
   uvicorn main:app --reload
   ```
3. **Open `index.html` in your browser** for a simple UI, or interact programmatically with the `/ask` endpoint.

## Project Structure

- `main.py` - FastAPI app and backend logic.
- `index.html` - Minimal front-end UI.
- `requirements.txt` (recommended) - List of dependencies.

## License

This project is provided under the MIT License.

---

**Author:** [anwar-genai](https://github.com/anwar-genai)
