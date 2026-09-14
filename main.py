"""
main.py
-------
The file you actually run: `python main.py`

Flow:
1. If the vector store is empty, read + chunk + embed all PDFs in data/
2. Start a question loop where you type questions and get grounded answers
"""

import config
from pdf_loader import load_and_chunk_all_pdfs
from chatbot import RAGChatbot


def build_index_if_needed(bot: RAGChatbot):
    if bot.vector_store.is_empty():
        print("No index found yet — building one from your PDFs...\n")
        chunks = load_and_chunk_all_pdfs()
        bot.vector_store.add_chunks(chunks)
        print(f"\nIndexed {len(chunks)} chunks total. Ready to chat.\n")
    else:
        print("Existing index found — skipping re-indexing.")
        print("(Delete the chroma_db/ folder if you want to rebuild from scratch.)\n")


def chat_loop(bot: RAGChatbot):
    print("Ask questions about your documents. Type 'quit' to exit.\n")
    while True:
        question = input("You: ").strip()
        if question.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        if not question:
            continue

        answer = bot.answer(question)
        print(f"\nBot: {answer}\n")


def main():
    if not config.GEMINI_API_KEY:
        raise RuntimeError(
            "No API key found. Copy .env.example to .env and add your GEMINI_API_KEY."
        )

    bot = RAGChatbot()
    build_index_if_needed(bot)
    chat_loop(bot)


if __name__ == "__main__":
    main()
