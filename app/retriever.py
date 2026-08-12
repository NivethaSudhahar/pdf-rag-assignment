import os

from dotenv import load_dotenv
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer


load_dotenv()


QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "pdf_documents",
)

EMBEDDING_MODEL = "all-MiniLM-L6-v2"


class Retriever:

    def __init__(self):
        if not QDRANT_URL:
            raise ValueError("QDRANT_URL is missing from .env")

        if not QDRANT_API_KEY:
            raise ValueError("QDRANT_API_KEY is missing from .env")

        print("Connecting to Qdrant...")

        self.client = QdrantClient(
            url=QDRANT_URL,
            api_key=QDRANT_API_KEY,
        )

        print("Loading embedding model...")

        self.model = SentenceTransformer(
            EMBEDDING_MODEL
        )

    def search(
        self,
        query: str,
        limit: int = 5,
        score_threshold: float = 0.35,
    ):
        """
        Retrieve the most relevant PDF chunks for a query.

        Only chunks above the similarity threshold are returned.
        This helps prevent the LLM from answering questions that
        are not supported by the supplied documents.
        """

        if not query.strip():
            return []

        query_embedding = self.model.encode(
            query,
            normalize_embeddings=True,
        ).tolist()

        results = self.client.query_points(
            collection_name=COLLECTION_NAME,
            query=query_embedding,
            limit=limit,
            with_payload=True,
        )

        retrieved_chunks = []

        for result in results.points:

            # Ignore weak matches
            if result.score < score_threshold:
                continue

            payload = result.payload or {}

            text = payload.get("text")

            if not text:
                continue

            retrieved_chunks.append(
                {
                    "score": result.score,
                    "document_name": payload.get(
                        "document_name"
                    ),
                    "page_number": payload.get(
                        "page_number"
                    ),
                    "text": text,
                }
            )

        return retrieved_chunks


if __name__ == "__main__":

    retriever = Retriever()

    while True:

        question = input(
            "Enter your question (or type 'exit'): "
        )

        if question.lower().strip() == "exit":
            break

        if not question.strip():
            continue

        results = retriever.search(question)

        print("\nRetrieved chunks:\n")

        if not results:
            print(
                "No sufficiently relevant information "
                "was found in the supplied documents."
            )
            continue

        for i, result in enumerate(
            results,
            start=1,
        ):

            print(f"--- Result {i} ---")

            print(
                f"Score: {result['score']:.4f}"
            )

            print(
                f"Document: "
                f"{result['document_name']}"
            )

            print(
                f"Page: "
                f"{result['page_number']}"
            )

            print(
                f"Text: "
                f"{result['text']}"
            )

            print()