# IncidentIQ – AI-Powered Cloud Incident Intelligence Platform

An AI-powered cloud incident investigation assistant that helps engineers understand infrastructure failures, identify potential root causes, and find relevant troubleshooting procedures using Retrieval-Augmented Generation (RAG).

IncidentIQ combines semantic search, keyword-based retrieval, Reciprocal Rank Fusion (RRF), cross-encoder reranking, and Large Language Models (LLMs) to generate evidence-grounded troubleshooting recommendations with source references.

Instead of manually searching through technical documentation, historical incident reports, and application logs, engineers can use IncidentIQ to investigate infrastructure problems through natural language queries.

> **Project Status:** Active Development

---

## Overview

Cloud infrastructure incidents can involve multiple services, containers, databases, and networking components. Investigating these issues often requires engineers to search through documentation, inspect application logs, and compare the problem with previously reported incidents.

IncidentIQ aims to simplify this investigation process through an AI-powered knowledge retrieval and reasoning pipeline.

The platform will:

- Retrieve relevant information from technical documentation and historical incident reports.
- Analyze infrastructure errors and application logs.
- Combine semantic and keyword-based retrieval to improve search relevance.
- Rerank retrieved information using a cross-encoder model.
- Generate troubleshooting recommendations grounded in retrieved evidence.
- Provide source references so engineers can trace the information behind an answer.
- Identify knowledge gaps when the available information is insufficient.

The primary objective is to build a reliable incident investigation assistant that prioritizes evidence over unsupported AI-generated answers.

---

## Problem Statement

Traditional incident investigation involves several manual activities:

1. Identifying the service or infrastructure component experiencing an issue.
2. Searching technical documentation for relevant troubleshooting procedures.
3. Examining application logs and error messages.
4. Looking for similar historical incidents.
5. Identifying possible causes and validating them.
6. Determining appropriate troubleshooting steps.

This process can be time-consuming, especially when information is distributed across multiple sources.

IncidentIQ addresses this problem by bringing relevant technical knowledge into a unified retrieval and AI-powered investigation workflow.

---

## Key Features

### 1. Knowledge Base Ingestion

Load and process technical documentation and historical incident reports.

- Markdown document loading.
- Text extraction and preprocessing.
- Recursive character-based chunking.
- Chunk overlap to preserve contextual information.
- Embedding generation using Ollama.
- Storage of document chunks and embeddings in PostgreSQL.

### 2. Semantic Search

Use vector embeddings to retrieve information based on semantic similarity rather than relying only on exact keyword matches.

- Generate query embeddings.
- Perform vector similarity search using pgvector.
- Retrieve semantically relevant document chunks.

### 3. Keyword-Based Search

Use PostgreSQL Full-Text Search to identify documents containing relevant technical terms.

This is particularly useful for queries involving:

- Kubernetes error states.
- Exception messages.
- Service names.
- Infrastructure components.
- Specific error codes and keywords.

### 4. Hybrid Search

Combine semantic search and keyword-based search to improve retrieval quality.

IncidentIQ uses:

- Vector similarity search.
- PostgreSQL Full-Text Search.
- Reciprocal Rank Fusion (RRF).

RRF combines the rankings from both retrieval methods without directly comparing their differently scaled relevance scores.

### 5. Cross-Encoder Reranking

Use the BAAI BGE Reranker model to improve the ordering of retrieved document chunks.

The reranker evaluates each query-document pair and assigns a relevance score.

This helps prioritize the most relevant evidence before sending it to the language model.

### 6. RAG-Based Answer Generation

Use retrieved knowledge as context for the language model.

The generation pipeline is designed to:

- Answer using retrieved evidence.
- Avoid inventing unsupported facts.
- Explain possible causes.
- Provide structured troubleshooting guidance.
- Reference source document and chunk IDs.
- Acknowledge when available information is insufficient.

### 7. Log Analysis

Planned functionality to process incident logs and extract useful information such as:

- Error messages.
- Log severity.
- Service names.
- Timestamps.
- Potential failure indicators.

### 8. Evidence Validation and Fallback

Planned functionality to validate whether retrieved evidence adequately supports an answer.

When sufficient evidence is unavailable, IncidentIQ should avoid generating an unsupported diagnosis and instead explain the knowledge gap.

### 9. Knowledge Gap Tracking

Planned functionality to record unanswered questions and identify areas where the knowledge base needs additional documentation.

### 10. Feedback and Evaluation

Planned functionality to collect user feedback and evaluate retrieval and generation quality using custom evaluation datasets and RAG evaluation metrics.

---

## System Architecture

The platform follows a Retrieval-Augmented Generation architecture.

### High-Level Workflow

```mermaid
flowchart TD
    A[Technical Documentation] --> B[Document Loader]
    C[Historical Incidents] --> B
    D[Incident Logs] --> B

    B --> E[Text Processing]
    E --> F[Chunking]
    F --> G[Embedding Generation]
    G --> H[(PostgreSQL + pgvector)]

    I[User Query] --> J[Query Embedding]
    J --> K[Vector Search]
    I --> L[Keyword Search]

    H --> K
    K --> M[Reciprocal Rank Fusion]
    L --> M

    M --> N[BGE Cross-Encoder Reranker]
    N --> O[Evidence Validation]
    O --> P[Groq LLM]
    P --> Q[Answer with Source References]
```

### Detailed Retrieval Pipeline

**Step 1 – Query Processing**

Receive a natural language question from the user and extract useful keywords for keyword-based retrieval.

**Step 2 – Query Embedding**

Generate an embedding using the local Ollama embedding model.

**Step 3 – Parallel Retrieval**

Retrieve relevant chunks using:

- Vector similarity search.
- PostgreSQL Full-Text Search.

**Step 4 – Reciprocal Rank Fusion**

Combine the two result lists using the RRF algorithm.

**Step 5 – Reranking**

Use BGE Cross-Encoder to evaluate query-document relevance and reorder the retrieved candidates.

**Step 6 – Evidence Validation**

Evaluate whether the retrieved evidence is sufficient to support an answer. This is a planned pipeline stage.

**Step 7 – Answer Generation**

Send the question and retrieved context to Groq for LLM-based response generation.

**Step 8 – Source References**

Return the generated answer with document and chunk references.

---

## Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Backend | Python, FastAPI | API and backend services |
| Database | PostgreSQL 18 | Persistent storage |
| Vector Database | pgvector | Embedding storage and similarity search |
| Embeddings | Ollama – nomic-embed-text | Local embedding generation |
| LLM | Groq – GPT OSS 120B | Response generation |
| Retrieval | PostgreSQL Full-Text Search | Keyword-based retrieval |
| Ranking | Reciprocal Rank Fusion | Combining retrieval rankings |
| Reranking | BAAI BGE Reranker Base | Query-document relevance ranking |
| ORM | SQLAlchemy | Database operations |
| Migrations | Alembic | Database schema management |
| Chunking | LangChain Text Splitters | Document chunking |
| Frontend | React | Planned user interface |
| Evaluation | Ragas and custom test cases | Planned RAG evaluation |
| Deployment | Docker | Planned containerization |

---

## Knowledge Base

IncidentIQ uses curated technical documentation, public incident reports, and synthetic sample logs.

### Technical Documentation

**Kubernetes**

- CrashLoopBackOff troubleshooting.
- Debugging running Pods.
- OOMKilled troubleshooting.
- ImagePullBackOff troubleshooting.
- Service connection issues.

**Docker**

- Container runtime troubleshooting.
- Container networking.
- Storage and volume troubleshooting.
- Resource and health troubleshooting.

### Historical Incident Reports

The knowledge base includes public incident summaries based on:

- Google SRE Workbook case studies.
- Google infrastructure outage reports.
- GitHub database connection saturation incident.
- AWS S3 US-East-1 outage.

### Synthetic Sample Logs

Synthetic examples are included to represent common infrastructure failures:

- CrashLoopBackOff.
- OOMKilled.
- ImagePullBackOff.
- Database connection timeout.
- Connection refused.

**Data provenance:** Historical incidents are based on publicly available reports. Technical documentation consists of curated summaries of official documentation. Sample logs are synthetic examples, not actual production logs.

---

## Database Design

IncidentIQ uses PostgreSQL as its primary database, with pgvector for vector storage.

The current database schema includes the following tables:

| Table | Responsibility |
|---|---|
| `documents` | Stores document information |
| `document_chunks` | Stores chunk content, metadata, and embeddings |
| `incidents` | Stores historical incident information |
| `incident_logs` | Stores incident log records |
| `query_history` | Stores user queries and generated responses |
| `feedback` | Stores user feedback |

### Vector Storage

The embedding model `nomic-embed-text` generates 768-dimensional vectors.

These vectors are stored using:

```python
Vector(768)
```

PostgreSQL pgvector supports similarity-based retrieval directly within the database.

---

## Project Structure

```text
incidentiq-cloud-assistant/
│
├── backend/
│   ├── app/
│   │   ├── core/
│   │   ├── db/
│   │   │   └── session.py
│   │   ├── models/
│   │   │   ├── document.py
│   │   │   ├── document_chunk.py
│   │   │   ├── incident.py
│   │   │   ├── incident_log.py
│   │   │   ├── query_history.py
│   │   │   └── feedback.py
│   │   ├── schemas/
│   │   ├── services/
│   │   │   ├── document_service.py
│   │   │   ├── query_processor.py
│   │   │   ├── retrieval_service.py
│   │   │   ├── reranker_service.py
│   │   │   └── llm_service.py
│   │   ├── utils/
│   │   └── main.py
│   │
│   ├── ingestion/
│   │   ├── loader.py
│   │   ├── chunker.py
│   │   ├── embedder.py
│   │   └── process_documents.py
│   │
│   ├── migrations/
│   ├── tests/
│   ├── .env
│   ├── alembic.ini
│   └── requirements.txt
│
├── data/
│   ├── documentation/
│   │   ├── docker/
│   │   └── kubernetes/
│   ├── incidents/
│   └── sample_logs/
│
├── frontend/
│
├── .gitignore
└── README.md
```

---

## Installation and Setup

### Prerequisites

Install the following:

- Python 3.11 or later.
- PostgreSQL with pgvector extension.
- Ollama.
- Git.
- Groq API key.

### 1. Clone the Repository

```bash
git clone https://github.com/Veereshp984/incidentiq-cloud-assistant.git

cd incidentiq-cloud-assistant
```

### 2. Create a Virtual Environment

```bash
cd backend

python -m venv venv
```

Activate on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named:

```sql
CREATE DATABASE cloud_incident_db;
```

Connect to the database and enable pgvector:

```sql
CREATE EXTENSION vector;
```

### 5. Configure Environment Variables

Create a `.env` file inside the `backend` directory.

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/cloud_incident_db

GROQ_API_KEY=your_groq_api_key
```

Replace the database credentials and port with your local PostgreSQL configuration.

Never commit `.env` or expose API keys publicly.

### 6. Download the Embedding Model

Start Ollama and pull the embedding model:

```bash
ollama pull nomic-embed-text
```

### 7. Run Database Migrations

From the backend directory:

```bash
alembic upgrade head
```

### 8. Start the FastAPI Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Running the Current Ingestion and Retrieval Tests

The backend includes individual test scripts for the implemented components.

Run them from the `backend` directory.

**Document loading**

```bash
python -m tests.test_loader
```

**Chunking**

```bash
python -m tests.test_chunker
```

**Embedding generation**

```bash
python -m tests.test_embedder
```

**Hybrid retrieval**

```bash
python -m tests.test_hybrid_search
```

**Reranking**

```bash
python -m tests.test_reranker
```

**Complete RAG pipeline**

```bash
python -m tests.test_rag_pipeline
```

---

## Example Use Case

**User Question**

```text
What causes CrashLoopBackOff in Kubernetes?
```

**Investigation Workflow**

1. Convert the question into an embedding.
2. Search the knowledge base using vector similarity.
3. Search for matching terms using PostgreSQL Full-Text Search.
4. Combine retrieval results using RRF.
5. Rerank the retrieved chunks using BGE.
6. Send the retrieved evidence and question to Groq.
7. Generate a structured troubleshooting response.

**Expected Answer Categories**

- Application-level errors.
- Configuration problems.
- Resource constraints.
- Liveness and startup probe failures.
- Potential diagnostic steps.

The generated answer should include references to the supporting document and chunk IDs.

---

## Reliability and Safety Principles

IncidentIQ is designed around evidence-grounded troubleshooting.

The intended reliability principles are:

1. **Evidence-first generation:** Use retrieved knowledge as the primary basis for answers.
2. **Source traceability:** Include references to supporting documents and chunks.
3. **No unsupported root causes:** Distinguish confirmed information from possible explanations.
4. **Knowledge-gap awareness:** Acknowledge when the knowledge base lacks sufficient evidence.
5. **Human verification:** Treat generated recommendations as guidance that engineers should validate before applying them.
6. **Safe diagnostics:** Recommend diagnostic commands without automatically executing them against production infrastructure.
7. **Sensitive-data protection:** Avoid sending secrets, credentials, or unapproved production logs to external LLM services.

---

## Development Roadmap

The project is being developed incrementally.

### Phase 1 – Foundation and Knowledge Ingestion

- [x] Project structure.
- [x] FastAPI backend setup.
- [x] PostgreSQL connection.
- [x] pgvector installation and configuration.
- [x] SQLAlchemy database models.
- [x] Alembic migrations.
- [x] Markdown document loader.
- [x] Recursive text chunking.
- [x] Ollama embedding generation.
- [x] Document and chunk storage.

### Phase 2 – Retrieval Pipeline

- [x] Vector similarity search.
- [x] PostgreSQL Full-Text Search.
- [x] Query preprocessing.
- [x] Reciprocal Rank Fusion.
- [x] BGE cross-encoder reranking.
- [x] Hybrid retrieval testing.

### Phase 3 – LLM Integration

- [x] RAG prompt construction.
- [x] Groq API integration.
- [x] GPT OSS 120B response generation.
- [x] Source document and chunk references in prompts.
- [x] End-to-end RAG pipeline test.

### Phase 4 – Reliability and Evaluation

- [ ] Evidence sufficiency validation.
- [ ] Unsupported-answer fallback.
- [ ] Source citation validation.
- [ ] Knowledge-gap tracking.
- [ ] User feedback integration.
- [ ] Retrieval and generation evaluation.
- [ ] Ragas integration.
- [ ] Custom evaluation dataset.

### Phase 5 – Incident and Log Intelligence

- [ ] Log file ingestion.
- [ ] Log parsing and normalization.
- [ ] Error and severity extraction.
- [ ] Incident-to-document association.
- [ ] Historical incident similarity search.
- [ ] Structured incident investigation.

### Phase 6 – Frontend Development

- [ ] React application.
- [ ] Incident investigation interface.
- [ ] Natural language query interface.
- [ ] Log upload functionality.
- [ ] Retrieved source display.
- [ ] Structured troubleshooting results.
- [ ] Feedback interface.

### Phase 7 – Deployment and Optimization

- [ ] Dockerize backend and frontend.
- [ ] Database containerization.
- [ ] Environment-based configuration.
- [ ] API error handling and logging.
- [ ] Performance optimization.
- [ ] End-to-end testing.
- [ ] Deployment.

---

## Future Enhancements

Potential future improvements include:

- Advanced root-cause analysis.
- Multi-step diagnostic reasoning.
- Support for additional cloud platforms.
- Kubernetes cluster observability integrations.
- Runbook recommendation and prioritization.
- More advanced retrieval strategies.
- Automated evaluation and regression testing.
- Knowledge base update and version management.

---

## Why IncidentIQ?

IncidentIQ explores how modern AI engineering techniques can be applied to practical infrastructure operations.

The project brings together:

- Retrieval-Augmented Generation.
- Vector databases.
- Hybrid information retrieval.
- Reciprocal Rank Fusion.
- Cross-encoder reranking.
- Prompt engineering.
- Evidence-grounded LLM generation.
- Backend API development.
- Database engineering.

The long-term goal is to build a reliable AI assistant that helps engineers investigate infrastructure incidents faster while keeping troubleshooting recommendations traceable, explainable, and grounded in technical evidence.

---

## Author

**Veeresh Pasare**

AI Engineer | Generative AI | RAG | Python | FastAPI

GitHub: https://github.com/Veereshp984

---

*IncidentIQ is an actively developed project. Features listed in the development roadmap are planned and will be updated as implementation progresses.*
