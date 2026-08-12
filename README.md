📚 PDF RAG Assignment
A Retrieval-Augmented Generation (RAG) application for answering questions based on a collection of legal documents/PDFs.
It retrieves relevant information using semantic search and generates grounded answers with an LLM.\

✨ Features
PDF-based question answering
Semantic search with vector embeddings
Qdrant vector database for storage & retrieval
Sentence Transformers for embeddings
OpenRouter API for LLM answer generation
Source + page references for transparency
Handles out-of-context questions gracefully
Interactive CLI interface
Environment-based configuration for credentials

🛠 Tech Stack
Python
Sentence Transformers
Qdrant
OpenRouter
python-dotenv
PDF processing & vector similarity search
Retrieval-Augmented Generation (RAG) pipeline

📂 Project Structure
pdf-rag-assignment/
│
├── app/                # Main application code
│   ├── __init__.py
│   ├── config.py       # Loads environment variables
│   ├── rag.py          # RAG pipeline
│   └── ...
│
├── data/               # Knowledge base PDFs
│   └── *.pdf
│
├── .env.example        # Example environment config
├── .gitignore
├── requirements.txt    # Dependencies
└── README.md

⚙️ Configuration
Environment variables are required for API credentials. Create a .env file in root folder:
OPENROUTER_API_KEY=your_openrouter_api_key
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key

🚀 Installation
Clone the repository
bash
git clone https://github.com/NivethaSudhahar/pdf-rag-assignment
cd pdf-rag-assignment

Create a virtual environment
Windows:
bash
python -m venv .venv
.venv\Scripts\activate

Linux/macOS:
bash
python3 -m venv .venv
source .venv/bin/activate

Install dependencies
bash
pip install -r requirements.txt
Configure environment variables (see .env.example).

▶️ Running the Application
python -m app.rag
Expected startup:
Loading retriever...
Connecting to Qdrant...
Loading embedding model...
Loading generator...

RAG application ready!

❓ Example Questions
What is the right to travel abroad according to the Maneka Gandhi case?
What is Section 10(3)(c) of the Passports Act, 1967?
How is the right to travel abroad connected with the right to privacy in the Puttaswamy judgment?
What role did natural justice play in the Maneka Gandhi case?
What is the proportionality test?
Out-of-context example:
Q: What is the capital of Australia?
A: The information is not available in the supplied documents.

🧩 Design Decisions
Why RAG? Ensures answers are grounded in supplied legal documents.
Why Vector Search? Captures semantic meaning beyond keywords.
Why Qdrant? Efficient similarity search + metadata storage.
Why Sentence Transformers? Lightweight, local embeddings.
Why OpenRouter? Flexible API access to LLMs.

🔒 Security
API credentials stored in .env (never commit actual keys).
.gitignore includes .env, .venv/, __pycache__/, *.pyc.
.env.example contains only placeholders.

⚠️ Limitations
Answer quality depends on document + retrieval quality.
Broad questions may yield less precise context.
Out-of-scope queries return “not available.”
LLM output depends on retrieved context + model.
OpenRouter API rate limits may affect responses.

🌱 Future Improvements
Better PDF text extraction & chunking
Hybrid keyword + semantic search
Reranking & confidence thresholds
Automatic PDF ingestion
Web-based UI
Streaming responses & conversation history
Improved citation formatting
Embedding/response caching

👩‍💻 Author
Nivetha Sudhahar  
Full Stack Developer

Technical Interests:  
React · Next.js · Node.js · Python · REST APIs · AI Applications · RAG · Vector Databases · Full Stack Development
