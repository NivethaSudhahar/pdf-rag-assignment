# PDF RAG Assignment

A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about a collection of legal documents/PDFs.

The application retrieves relevant information from the indexed documents using semantic search and uses an LLM to generate answers based on the retrieved context.

---

## Features

- PDF document-based question answering
- Semantic search using vector embeddings
- Qdrant vector database for storing and retrieving document embeddings
- Sentence Transformers for generating embeddings
- OpenRouter API for LLM-based answer generation
- Source and page references for retrieved information
- Handles questions outside the available documents
- Interactive command-line interface
- Environment-based configuration for API keys and credentials

---

## Tech Stack

- Python
- Sentence Transformers
- Qdrant
- OpenRouter
- python-dotenv
- PDF processing
- Vector similarity search
- Retrieval-Augmented Generation (RAG)

---

## Project Structure

```text
pdf-rag-assignment/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── rag.py
│   └── ...
│
├── data/
│   └── *.pdf
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
app/

Contains the main application source code.

config.py

Loads environment variables and stores application configuration such as:

OpenRouter API key
Qdrant URL
Qdrant API key
Collection name
Embedding model

Example configuration:

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

COLLECTION_NAME = "pdf_documents"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
rag.py

Contains the main RAG application flow.

It:

Loads the retriever
Connects to Qdrant
Loads the embedding model
Loads the LLM generator
Accepts questions from the user
Retrieves relevant document chunks
Generates an answer using the retrieved context
Displays the sources used for the answer
data/

Contains the PDF documents used as the knowledge base.

How It Works

The application follows a Retrieval-Augmented Generation pipeline.

                 PDF Documents
                       |
                       v
                Text Extraction
                       |
                       v
                 Text Chunking
                       |
                       v
              Generate Embeddings
                       |
                       v
                Qdrant Vector DB
                       |
                       |
User Question --------+
       |
       v
Generate Query Embedding
       |
       v
Semantic Similarity Search
       |
       v
Relevant Document Chunks
       |
       v
Build LLM Context
       |
       v
OpenRouter / LLM
       |
       v
Generated Answer
       |
       v
Answer + Sources
1. PDF Document Processing

The PDF documents are used as the knowledge base for the application.

The text is extracted from the PDFs and divided into smaller chunks.

PDF
 |
 +-- Page 1
 +-- Page 2
 +-- Page 3
 |
 v
Text Chunks
 |
 +-- Chunk 1
 +-- Chunk 2
 +-- Chunk 3
 +-- ...

Each chunk can contain metadata such as:

Document name
Page number
Text content

This metadata is later used to display the source of the answer.

2. Generate Embeddings

Each text chunk is converted into a numerical vector using:

sentence-transformers/all-MiniLM-L6-v2

The embedding represents the semantic meaning of the text.

For example:

"right to travel abroad"

        |
        v

Embedding Model

        |
        v

[0.021, -0.145, 0.382, ...]

The same embedding model is used for both documents and user questions.

3. Store Embeddings in Qdrant

The generated embeddings are stored in Qdrant.

Qdrant acts as the vector database.

Each vector is associated with the original text and metadata.

Qdrant

Vector
 |
 +-- Text
 +-- Document name
 +-- Page number
 +-- Metadata

This allows the application to search the document collection based on semantic similarity.

4. User Question

The application provides an interactive command-line interface.

Example:

Enter your question:
What is the right to travel abroad according to the Maneka Gandhi case?
5. Convert the Question into an Embedding

The user's question is passed through the same embedding model.

User Question
      |
      v
Embedding Model
      |
      v
Query Vector
6. Retrieve Relevant Documents

The query vector is sent to Qdrant.

Qdrant performs a similarity search against the stored document vectors.

For example:

User Question
      |
      v
Qdrant Similarity Search
      |
      +-- Relevant chunk - Page 43
      |
      +-- Relevant chunk - Page 25
      |
      +-- Relevant chunk - Page 19
      |
      +-- Other related chunks

The most relevant chunks are selected as context.

7. Build the Context

The retrieved chunks are combined and provided to the language model along with the original question.

The goal is to make the LLM answer using the information retrieved from the supplied documents.

This helps keep the answer grounded in the provided PDFs.

8. Generate the Answer

The retrieved context and user question are sent to the LLM through OpenRouter.

The LLM generates a natural-language answer based on the retrieved information.

Example:

Question:

What did Satwant Singh Sawhney's case establish about
the right to travel abroad?

Retrieved Context:

The right to go abroad was included within personal
liberty under Article 21...

Generated Answer:

The case established that the right to travel abroad
is a fundamental right protected under Article 21...
9. Display Sources

The application displays the retrieved sources along with the answer.

Example:

SOURCES

Source 1

Document:
02_Maneka_Gandhi_vs_Union_of_India_p0683-p0794.pdf

Page:
43

Relevance Score:
0.70

This makes the answer easier to verify against the original documents.

Out-of-Context Questions

The application is designed to avoid answering questions that are unrelated to the supplied documents.

For example:

Enter your question:
What is the capital of Australia?

If the supplied documents do not contain relevant information, the application responds:

The information is not available in the supplied documents.

This helps keep the system grounded in the provided knowledge base instead of allowing the LLM to answer unrelated general-knowledge questions.

Environment Variables

The application uses environment variables for API credentials.

Create a .env file in the project root.

OPENROUTER_API_KEY=your_openrouter_api_key
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key

An example configuration is provided in:

.env.example
.env.example
OPENROUTER_API_KEY=your_openrouter_api_key
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key

Do not commit the actual .env file or API keys to GitHub.

Installation
1. Clone the Repository
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd pdf-rag-assignment
2. Create a Virtual Environment
Windows
python -m venv .venv

Activate it:

.venv\Scripts\activate
Linux / macOS
python3 -m venv .venv

Activate it:

source .venv/bin/activate
3. Install Dependencies
pip install -r requirements.txt
4. Configure Environment Variables

Create a .env file based on .env.example.

OPENROUTER_API_KEY=your_actual_openrouter_api_key
QDRANT_URL=your_actual_qdrant_url
QDRANT_API_KEY=your_actual_qdrant_api_key

The application validates that the required environment variables are present before starting.

Running the Application

Run:

python -m app.rag

The application should start with:

Loading retriever...
Connecting to Qdrant...
Loading embedding model...
Loading generator...

RAG application ready!

Enter your question:

You can then enter questions related to the supplied documents.

Example Questions
Question 1
What is the right to travel abroad according to the Maneka Gandhi case?
Question 2
What is Section 10(3)(c) of the Passports Act, 1967?
Question 3
How is the right to travel abroad connected with the right to privacy in the Puttaswamy judgment?
Question 4
What did Satwant Singh Sawhney's case establish about the right to travel abroad?
Question 5
What role did natural justice play in the Maneka Gandhi case?
Question 6
What is the proportionality test?
Out-of-Context Test
What is the capital of Australia?

Expected response:

The information is not available in the supplied documents.
Design Decisions
Why RAG?

A general-purpose LLM can generate answers from its pre-trained knowledge.

However, for this application, answers should be based on the supplied legal documents.

RAG solves this by:

Retrieving relevant document content.
Providing the retrieved content to the LLM.
Generating an answer based on that context.

This makes the generated answers more grounded and traceable.

Why Vector Search?

Keyword search can fail when the question and document use different words but have similar meanings.

For example:

Question:

Can the government restrict someone's ability to travel abroad?

Document:

The State may impose restrictions upon the right to go abroad.

The wording is different, but the concepts are related.

Semantic embeddings allow the application to identify this relationship.

Why Qdrant?

Qdrant is used as the vector database because it provides efficient similarity search over embeddings.

It also allows the application to store document metadata along with the vectors.

Why Sentence Transformers?

The project uses:

sentence-transformers/all-MiniLM-L6-v2

It is a lightweight embedding model that is suitable for semantic search and can run locally without requiring a separate embedding API.

Why OpenRouter?

OpenRouter provides an API interface for accessing supported language models.

In this application, OpenRouter is used for the answer-generation stage, while the embedding and retrieval stages are handled separately.

Security

API credentials are loaded from environment variables.

The following files should NOT be committed:

.env

The .gitignore should contain:

.env
.venv/
__pycache__/
*.pyc

The following file can be safely committed:

.env.example

The .env.example file must contain only placeholder values.

Never commit actual API keys to GitHub.

Error Handling

The application validates required configuration values before starting.

For example:

OPENROUTER_API_KEY is missing

or:

QDRANT_URL is missing

or:

QDRANT_API_KEY is missing

This prevents the application from starting with incomplete configuration.

Limitations
Answer quality depends on document quality and retrieval quality.
Very broad questions may retrieve less precise context.
If relevant information is not present in the supplied documents, the system cannot provide a document-grounded answer.
LLM output quality depends on the retrieved context and selected model.
OpenRouter API rate limits may affect response generation.
The current application is designed primarily for document-based question answering rather than general-purpose conversation.
Future Improvements

Possible improvements include:

Improved PDF text extraction
Better document chunking strategies
Hybrid keyword + semantic search
Reranking retrieved documents
Retrieval confidence thresholds
Automatic PDF ingestion
Conversation history
Streaming responses
Improved citation formatting
Automated evaluation using question/answer datasets
Embedding and response caching
Support for multiple document collections
Web-based user interface
Testing

The application can be tested using questions that are clearly answered by the supplied documents.

Examples:

What is the right to travel abroad according to the Maneka Gandhi case?

What is Section 10(3)(c) of the Passports Act, 1967?

How is the right to travel abroad connected with the right to privacy in the Puttaswamy judgment?

What did Satwant Singh Sawhney's case establish about the right to travel abroad?

What role did natural justice play in the Maneka Gandhi case?

What is the proportionality test?

An out-of-context question can also be used:

What is the capital of Australia?

The expected behavior is:

The information is not available in the supplied documents.
Example Application Output
RAG application ready!

Enter your question:
What is the right to travel abroad according to the Maneka Gandhi case?

======================================================================
QUESTION
======================================================================
What is the right to travel abroad according to the Maneka Gandhi case?

======================================================================
ANSWER
======================================================================

The Maneka Gandhi case held that the right to go abroad is a
fundamental right protected by Article 21...

======================================================================
SOURCES
======================================================================

Source 1
Document: 02_Maneka_Gandhi_vs_Union_of_India_p0683-p0794.pdf
Page: 43
Relevance Score: 0.63
Repository Contents

The repository contains:

Source code
PDF/document data
Environment configuration template
Dependency list
Git configuration
Documentation

Actual API credentials are intentionally excluded from the repository.

Author

Nivetha Sudhahar

Full Stack Developer

Technical interests:

React
Next.js
Node.js
Python
REST APIs
AI Applications
RAG
Vector Databases
Full Stack Development

### Before you paste it

There is **one thing you should change**:

```text
├── retriever.py
├── embeddings.py
