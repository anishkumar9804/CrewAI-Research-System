# 🔎 Multi-Agent Research Assistant (Local RAG + CrewAI + Ollama)

A fully local, offline-capable multi-agent research system. Give it a
topic, and three collaborating AI agents — a **Planner**, a
**Researcher**, and a **Writer** — break it down, gather evidence from
your own documents (RAG) and the live web, and produce a cited
markdown report.

No API keys required. Runs entirely on your machine using [Ollama](https://ollama.com).

## Why this project

Most "chat with your PDF" RAG demos stop at a single retrieval step.
This project goes further by combining:

- **Agent orchestration** (CrewAI) — a planner, researcher, and writer
  agent collaborate on a sequential pipeline instead of one monolithic
  prompt.
- **RAG over local documents** (LangChain + Chroma) — the researcher
  agent checks your own knowledge base first.
- **Tool-calling web search fallback** (DuckDuckGo) — the agent
  decides when local knowledge isn't enough and searches live.
- **Fully local LLM** (Ollama) — no cloud API costs, works offline.

## Architecture

```
User topic
   │
   ▼
┌─────────────┐     sub-questions     ┌──────────────┐    findings    ┌─────────────┐
│   Planner    │ ────────────────────▶│  Researcher   │───────────────▶│   Writer    │
│   Agent      │                       │  Agent        │                │   Agent     │
└─────────────┘                       │ (rag_search +  │                └─────────────┘
                                       │  web_search)   │                       │
                                       └───────┬────────┘                       ▼
                                               │                         Final markdown
                                       ┌───────▼────────┐                    report
                                       │  Chroma Vector  │
                                       │  Store (local   │
                                       │  documents)     │
                                       └────────────────┘
```

## Setup

### 1. Install Ollama and pull models

```bash
# Install from https://ollama.com if you haven't already
ollama pull llama3.1:8b
ollama pull nomic-embed-text
```

### 2. Clone and install dependencies

```bash
git clone https://github.com/<your-username>/multi-agent-research-assistant.git
cd multi-agent-research-assistant
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

### 3. Add your documents and build the vector store

Drop PDFs, `.txt`, or `.md` files into `data/sample_docs/` (a sample
file is already included), then run:

```bash
python ingest.py
```

### 4. Run it

**CLI:**
```bash
python crew.py "How is RAG being adopted in enterprise AI systems?"
```

**Web UI:**
```bash
streamlit run app.py
```

## Project structure

```
research-assistant/
├── agents/
│   └── definitions.py     # Planner, Researcher, Writer agent configs
├── tools/
│   └── rag_tools.py       # RAGSearchTool + WebSearchTool
├── data/sample_docs/       # Your source documents go here
├── vectorstore/            # Generated Chroma DB (gitignored)
├── config.py                # Env-based configuration
├── ingest.py                 # Builds the vector store
├── crew.py                    # Agent + task orchestration (CLI entrypoint)
├── app.py                      # Streamlit UI
└── requirements.txt
```

## Example output

Running:
```bash
python crew.py "Key challenges in deploying agentic AI systems in production"
```

produces `last_report.md` with an executive summary, one section per
sub-question (each grounded in cited local/web sources), and a
Sources section.

## Possible extensions

- Swap Ollama for OpenAI/Anthropic by changing `agents/definitions.py`'s `get_llm()`
- Add a `fact_checker` agent that verifies claims before the writer finalizes the report
- Add persistent memory across sessions with a SQLite-backed CrewAI memory store
- Deploy the Streamlit app to Streamlit Community Cloud or HuggingFace Spaces (note: cloud deploys need a hosted LLM since they can't reach your local Ollama)

## License

MIT
