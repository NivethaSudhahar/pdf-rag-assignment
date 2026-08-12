import os
import uuid
import time
from pathlib import Path

from dotenv import load_dotenv
from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer

from app.pdf_loader import load_pdfs


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "pdf_documents"
)

EMBEDDING_MODEL = "all-MiniLM-L6-v2"


# ==========================================
# MAIN
# ==========================================

def main():

    print("Connecting to Qdrant...")

    if not QDRANT_URL:
        raise ValueError("QDRANT_URL is missing from .env")

    if not QDRANT_API_KEY:
        raise ValueError("QDRANT_API_KEY is missing from .env")

    # Longer timeout because we are uploading many vectors
    client = QdrantClient(
        url=QDRANT_URL,
        api_key=QDRANT_API_KEY,
        timeout=120,
    )

    print("Connected to Qdrant!")


    # ==========================================
    # LOAD EMBEDDING MODEL
    # ==========================================

    print("Loading embedding model...")

    model = SentenceTransformer(
        EMBEDDING_MODEL
    )

    print("Embedding model loaded!")


    # ==========================================
    # PDF DIRECTORY
    # ==========================================

    BASE_DIR = Path(__file__).resolve().parent.parent

    PDF_DIRECTORY = BASE_DIR / "data" / "pdfs"

    print(
        f"Loading PDF chunks from: {PDF_DIRECTORY}"
    )

    if not PDF_DIRECTORY.exists():
        raise FileNotFoundError(
            f"PDF directory does not exist: {PDF_DIRECTORY}"
        )

    chunks = load_pdfs(PDF_DIRECTORY)

    print(
        f"Total chunks: {len(chunks)}"
    )


    # ==========================================
    # CHECK COLLECTION
    # ==========================================

    existing_collections = [
        collection.name
        for collection in client.get_collections().collections
    ]

    if COLLECTION_NAME not in existing_collections:

        print(
            f"Creating collection: {COLLECTION_NAME}"
        )

        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=384,
                distance=models.Distance.COSINE,
            ),
        )

        print("Collection created!")

    else:

        print(
            f"Collection already exists: {COLLECTION_NAME}"
        )


    # ==========================================
    # INGESTION
    # ==========================================

    print(
        "Generating embeddings and uploading to Qdrant..."
    )

    # Smaller batch to reduce timeout/connection issues
    batch_size = 16

    total_chunks = len(chunks)

    successful = 0

    for start in range(
        0,
        total_chunks,
        batch_size
    ):

        batch = chunks[
            start:start + batch_size
        ]

        # --------------------------------------
        # Extract text
        # --------------------------------------

        texts = [
            chunk["text"]
            for chunk in batch
        ]


        # --------------------------------------
        # Generate embeddings
        # --------------------------------------

        embeddings = model.encode(
            texts,
            show_progress_bar=False,
            normalize_embeddings=True,
        )


        # --------------------------------------
        # Create Qdrant points
        # --------------------------------------

        points = []

        for chunk, embedding in zip(
            batch,
            embeddings
        ):

            # IMPORTANT:
            # Always use UUID for Qdrant point ID
            point_id = str(uuid.uuid4())

            point = models.PointStruct(
                id=point_id,

                vector=embedding.tolist(),

                payload={
                    "document_name": chunk[
                        "document_name"
                    ],

                    "page_number": chunk[
                        "page_number"
                    ],

                    "text": chunk[
                        "text"
                    ],
                },
            )

            points.append(point)


        # --------------------------------------
        # Upload with retry
        # --------------------------------------

        uploaded = False

        for attempt in range(3):

            try:

                client.upsert(
                    collection_name=COLLECTION_NAME,
                    points=points,
                    wait=True,
                )

                uploaded = True

                break

            except Exception as e:

                print(
                    f"\nUpload failed "
                    f"(attempt {attempt + 1}/3): {e}"
                )

                if attempt < 2:

                    print(
                        "Retrying in 5 seconds..."
                    )

                    time.sleep(5)


        # --------------------------------------
        # Stop if upload failed
        # --------------------------------------

        if not uploaded:

            raise RuntimeError(
                f"Failed to upload batch starting at "
                f"{start} after 3 attempts."
            )


        # --------------------------------------
        # Progress
        # --------------------------------------

        successful += len(batch)

        print(
            f"Uploaded "
            f"{successful}/{total_chunks} chunks"
        )


    # ==========================================
    # COMPLETED
    # ==========================================

    print(
        "\n========================================"
    )

    print(
        "Ingestion completed successfully!"
    )

    print(
        "========================================"
    )


    # ==========================================
    # VERIFY COLLECTION
    # ==========================================

    collection_info = client.get_collection(
        COLLECTION_NAME
    )

    print(
        f"Collection: {COLLECTION_NAME}"
    )

    print(
        f"Points stored: "
        f"{collection_info.points_count}"
    )


# ==========================================
# ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()