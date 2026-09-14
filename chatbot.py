"""
chatbot.py
----------
Job: given a question, retrieve relevant chunks from the vector store,
stuff them into a prompt, and ask Gemini to answer using only that
context.

This is the "Retrieval-Augmented Generation" step: Retrieval (vector_store.search)
+ Augmentation (building the prompt below) + Generation (the API call).
"""

from google import genai
from google.genai.types import GenerateContentConfig
import config
from vector_store import VectorStore


SYSTEM_PROMPT = """You are a helpful assistant that answers questions using ONLY the
provided context from the user's documents. If the answer isn't in the
context, say you don't know rather than guessing. Keep answers concise.
When possible, mention which source document the answer came from."""


class RAGChatbot:
    def __init__(self):
        self.client = genai.Client(api_key=config.GEMINI_API_KEY)
        self.vector_store = VectorStore()

    def _build_prompt(self, question: str, chunks: list[dict]) -> str:
        """Format retrieved chunks + the question into one prompt string."""
        context_blocks = []
        for c in chunks:
            context_blocks.append(f"[Source: {c['source']}]\n{c['text']}")
        context_text = "\n\n---\n\n".join(context_blocks)

        return f"""Context from documents:
{context_text}

Question: {question}

Answer using only the context above."""

    def answer(self, question: str) -> str:
        # 1. Retrieve the most relevant chunks for this question
        chunks = self.vector_store.search(question)

        if not chunks:
            return "I couldn't find anything relevant in the documents."

        # 2. Build the augmented prompt
        user_prompt = self._build_prompt(question, chunks)

        # 3. Generate the answer
        response = self.client.models.generate_content(
            model=config.CHAT_MODEL,
            contents=user_prompt,
            config=GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.2,  # low temperature = more focused, less "creative"
            ),
        )

        return response.text
