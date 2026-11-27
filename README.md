# IncidentIQ – AI-Powered Cloud Incident Intelligence Platform

IncidentIQ is an AI-powered cloud incident investigation assistant designed to help engineers troubleshoot infrastructure failures using technical documentation, historical incident reports, and application logs.

It uses Retrieval-Augmented Generation (RAG), hybrid search, Reciprocal Rank Fusion (RRF), and cross-encoder reranking to retrieve relevant technical information and generate evidence-grounded troubleshooting recommendations with source references.

## Problem Statement

Investigating cloud infrastructure incidents often requires engineers to search through multiple documentation sources, examine application logs, and compare issues with historical incidents.

IncidentIQ aims to simplify this process by bringing relevant technical knowledge into one AI-powered investigation system.

## Key Features

- **Document Ingestion:** Load, process, chunk, and store technical documentation.
- **Semantic Search:** Retrieve relevant information using vector embeddings.
- **Keyword Search:** Find exact technical terms using PostgreSQL Full-Text Search.
- **Hybrid Retrieval:** Combine semantic and keyword search using Reciprocal Rank Fusion.
- **Reranking:** Improve retrieval relevance using BGE Cross-Encoder.
- **AI-Powered Investigation:** Generate troubleshooting recommendations using Groq LLMs.
- **Source References:** Include document and chunk references to support generated answers.
- **Evidence Validation:** Planned validation and fallback for insufficient evidence.
- **Log Analysis:** Planned analysis of infrastructure and application logs.

## System Architecture

```mermaid
flowchart TD
    A[Technical Documentation] --> B[Document Loader]
    C[Historical Incidents] --> B
    D[Incident Logs] --> B
    B --> E[Text Chunking]
    E --> F[Ollama Embeddings]
    F --> G[(PostgreSQL + pgvector)]

    H[User Query] --> I[Vector Search]
    H --> J[Keyword Search]
    G --> I
    I --> K[RRF]
    J --> K
    K --> L[BGE Reranker]
    L --> M[Groq LLM]
    M --> N[Grounded Answer with Sources]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API |
| PostgreSQL | Database |
| pgvector | Vector similarity search |
| Ollama | Local embedding generation |
| nomic-embed-text | Embedding model |
| Groq | LLM inference |
| GPT OSS 120B | Response generation |
| BAAI BGE Reranker | Document reranking |
| SQLAlchemy | ORM |
| Alembic | Database migrations |
| LangChain Text Splitters | Document chunking |
| React | Planned frontend |
| Docker | Planned deployment |

## Knowledge Base

The current knowledge base contains:

**Kubernetes Documentation**
- CrashLoopBackOff
- OOMKilled
- ImagePullBackOff
- Pod troubleshooting
- Service connection issues

**Docker Documentation**
- Container runtime
- Networking
- Storage and volumes
- Resource and health troubleshooting

**Historical Incidents**
- Google infrastructure incidents
- GitHub database connection saturation
- AWS S3 US-East-1 outage

**Synthetic Sample Logs**
- CrashLoopBackOff
- OOMKilled
- ImagePullBackOff
- Database connection timeout
- Connection refused

## Project Structure

```text
incidentiq-cloud-assistant/
│
├── backend/
│   ├── app/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── ingestion/
│   ├── migrations/
│   ├── tests/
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
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.11+
- PostgreSQL with pgvector
- Ollama
- Groq API key

### Clone the Repository

```bash
git clone https://github.com/Veereshp984/incidentiq-cloud-assistant.git

cd incidentiq-cloud-assistant
```

### Set Up Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file inside `backend/`.

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5433/cloud_incident_db

GROQ_API_KEY=your_groq_api_key
```

### Set Up Database

```sql
CREATE DATABASE cloud_incident_db;
```

Enable pgvector in the database:

```sql
CREATE EXTENSION vector;
```

Run migrations:

```bash
alembic upgrade head
```

### Download Embedding Model

```bash
ollama pull nomic-embed-text
```

### Start FastAPI

```bash
uvicorn app.main:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

## Example Use Case

**User Query:**

"What causes CrashLoopBackOff in Kubernetes?"

IncidentIQ retrieves relevant Kubernetes documentation using hybrid search, combines the results using RRF, reranks them using BGE, and sends the most relevant context to Groq.

The LLM generates a structured response explaining potential causes and troubleshooting recommendations with document and chunk references.

## Future Enhancements

- Evidence sufficiency validation and unsupported-answer fallback.
- Advanced log parsing and incident analysis.
- Historical incident similarity search.
- Knowledge-gap tracking.
- User feedback and RAG evaluation using Ragas.
- React-based investigation dashboard.
- Docker-based deployment.
- Advanced root-cause analysis.

## Author

**Veeresh Pasare**

AI Engineer | Generative AI | RAG | Python | FastAPI

[GitHub](https://github.com/Veereshp984)

---

*IncidentIQ is an actively developed project. Features described as planned are not yet implemented.*
