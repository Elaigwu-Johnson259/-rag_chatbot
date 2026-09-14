# PDF RAG Chatbot

A chatbot that answers questions using only the content of PDFs you give it.

## How it works (top to bottom)

1. **pdf_loader.py** — reads your PDFs and cuts them into overlapping text chunks
2. **vector_store.py** — turns each chunk into an embedding and stores it in a local vector database (ChromaDB)
3. **chatbot.py** — when you ask a question, finds the most relevant chunks and asks the LLM to answer using only those
4. **main.py** — the script you run; builds the index once, then lets you ask questions in a loop
5. **config.py** — every setting (chunk size, model names, folder paths) lives here

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Add your Gemini API key (get one free, no card required, at aistudio.google.com):
   ```
   cp .env.example .env
   ```
   Then open `.env` and paste your real key in place of `your-api-key-here`.

3. Drop your PDF(s) into the `data/` folder.

4. Run it:
   ```
   python main.py
   ```

The first run will read and index your PDFs (this uses a bit of your
free-tier quota for embeddings). After that, the index is saved in
`chroma_db/`, so future runs skip straight to the chat loop.

Note: Gemini's free tier has rate limits (requests per minute/day). If
you hit one while indexing a large PDF set, just wait a bit and rerun —
already-indexed chunks won't be re-embedded once they're in `chroma_db/`.

## Rebuilding the index

If you add or change PDFs later, delete the `chroma_db/` folder and
run `main.py` again — it will detect the empty store and rebuild.

## Things to try changing (config.py)

- `CHUNK_SIZE` / `CHUNK_OVERLAP` — smaller chunks = more precise retrieval
  but less context per chunk
- `TOP_K` — how many chunks get fed to the model per question
- `CHAT_MODEL` — swap for a different Gemini model
