import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_MODEL = os.getenv(
    "OPENROUTER_MODEL",
    "openai/gpt-oss-20b:free"
)

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


class Generator:

    def __init__(self):
        if not OPENROUTER_API_KEY:
            raise ValueError(
                "OPENROUTER_API_KEY is missing from .env"
            )

    def generate_answer(self, question: str, retrieved_chunks: list):
        """
        Generate an answer using only the retrieved PDF content.
        """

        if not retrieved_chunks:
            return {
                "answer": (
                    "The information is not available in the "
                    "supplied documents."
                ),
                "sources": [],
            }

        # ---------------------------------------------------------
        # Build context from retrieved chunks
        # ---------------------------------------------------------

        context_parts = []

        for i, chunk in enumerate(retrieved_chunks, start=1):

            context_parts.append(
                f"""
SOURCE {i}

Document: {chunk.get("document_name")}
Page: {chunk.get("page_number")}

Retrieved Text:
{chunk.get("text")}
"""
            )

        context = "\n".join(context_parts)

        # ---------------------------------------------------------
        # System prompt
        # ---------------------------------------------------------

        system_prompt = """
You are a document question-answering assistant.

Answer the user's question using ONLY the information contained
in the provided retrieved document excerpts.

Rules:

1. Do not use outside knowledge.
2. Do not invent or assume facts.
3. If the retrieved excerpts do not contain enough information
   to answer the question, say exactly:

"The information is not available in the supplied documents."

4. Give a concise and accurate answer.
5. Do not create citations yourself.
6. The application will display the document name, page number,
   relevance score, and retrieved text separately.
7. Every important claim in the answer must be supported by
   the retrieved excerpts.
8. Do not combine legal principles from different judgments
   unless the retrieved text explicitly connects them.
9. When the question refers to a specific case, prioritize
   excerpts from that case over references to the case in
   later judgments.
10. If different retrieved documents discuss the same legal
    issue, clearly distinguish them rather than treating them
    as one source.
11. Keep the answer concise.
"""

        user_prompt = f"""
Question:
{question}

Retrieved document excerpts:
{context}

Answer the question using only the excerpts above.
"""

        # ---------------------------------------------------------
        # API request
        # ---------------------------------------------------------

        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "PDF RAG Assignment",
        }

        data = {
            "model": OPENROUTER_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
            "temperature": 0.1,
        }

        # ---------------------------------------------------------
        # Retry temporary rate-limit errors
        # ---------------------------------------------------------

        max_retries = 3

        for attempt in range(max_retries):

            try:

                response = requests.post(
                    OPENROUTER_URL,
                    headers=headers,
                    json=data,
                    timeout=60,
                )

                # Rate limited
                if response.status_code == 429:

                    if attempt < max_retries - 1:

                        wait_time = 5 * (attempt + 1)

                        print(
                            f"\nOpenRouter rate limit reached. "
                            f"Retrying in {wait_time} seconds..."
                        )

                        time.sleep(wait_time)
                        continue

                    return {
                        "answer": (
                            "The AI service is temporarily "
                            "rate limited. Please try again "
                            "in a few moments."
                        ),
                        "sources": retrieved_chunks,
                    }

                # Other API errors
                response.raise_for_status()

                result = response.json()

                # -------------------------------------------------
                # Validate response
                # -------------------------------------------------

                if "choices" not in result or not result["choices"]:

                    return {
                        "answer": (
                            "The AI service returned an "
                            "unexpected response."
                        ),
                        "sources": retrieved_chunks,
                    }

                answer = result["choices"][0]["message"]["content"]

                return {
                    "answer": answer.strip(),
                    "sources": retrieved_chunks,
                }

            except requests.exceptions.Timeout:

                if attempt < max_retries - 1:

                    print(
                        "\nRequest timed out. "
                        "Retrying..."
                    )

                    time.sleep(3)
                    continue

                return {
                    "answer": (
                        "The AI service request timed out. "
                        "Please try again."
                    ),
                    "sources": retrieved_chunks,
                }

            except requests.exceptions.RequestException as e:

                print(f"\nOpenRouter request failed: {e}")

                return {
                    "answer": (
                        "Unable to contact the AI service. "
                        "Please try again later."
                    ),
                    "sources": retrieved_chunks,
                }