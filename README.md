# 🦅 LLM-ASSISTED COREP REPORTING ASSISTANT

> **Decision support tool for regulatory analysts focusing on UK PRA COREP reporting.**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Framework: Groq](https://img.shields.io/badge/LLM-Groq-orange.svg)](https://groq.com/)

---

## 📖 Overview

The **LLM-Assisted COREP Reporting Assistant** is a prototype designed to assist regulatory analysts in navigating the complex world of **Common Reporting (COREP)**. It leverages Large Language Models (LLMs) and Vector Search (RAG) to provide grounded, audit-ready mappings from user scenarios to specific COREP templates, rows, and columns.

### ✨ Key Features

-   **Grounded Reasoning**: Uses Retrieval-Augmented Generation (RAG) to cite specific CRR articles and PRA rulebooks.
-   **Deterministic Mappings**: Strict adherence to approved regulatory whitelists for CET1, AT1, and Tier 2 capital.
-   **Validation Engine**: Automatically flags responses that lack sufficient evidence or required scenario values.
-   **Auditability**: Every response includes an audit trail with document excerpts and confidence levels.
-   **Clean UI**: Elegant terminal-based interface with suppressed technical noise for professional demos.

---

## 🛠️ Architecture

The system follows a modular pipeline:

1.  **Ingestion**: Loads regulatory PDFs from `01_RULEBOOKS_PRA` and `02_COREP_TEMPLATES_AND_INSTRUCTIONS`.
2.  **Indexing**: Creates a high-performance FAISS vector index using `all-MiniLM-L6-v2` embeddings.
3.  **Retrieval**: Fetches relevant regulatory context for any given query.
4.  **Reasoning**: Processes query + scenario + context using Groq's high-speed Llama models.
5.  **Output**: Produces validated, schema-compliant JSON transformed into a beautiful terminal display.

---

## 🚀 Getting Started

### Prerequisites

-   Python 3.8 or higher
-   A Groq API Key (get one at [console.groq.com](https://console.groq.com/))

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Sani05M/LLM_COREP.git
   cd LLM_COREP
   ```

2. **Set up a virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API Key**:
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_actual_api_key_here
   ```

---

## 🖥️ Usage

Run the main application:

```bash
python -m src.main
```

### Examples

**User Question:** *"Where should I report Common Equity Tier 1 capital?"*
**Scenario:** *"The firm has £100m in paid-up capital instruments."*

The assistant will map this to **Template C 01.00**, **Row 010**, **Column 010** with references to **CRR Article 26**.

---

## 📁 Project Structure

```text
LLM_COREP_PROJECT/
├── 01_RULEBOOKS_PRA/      # Regulatory source documents
├── 02_COREP_TEMPLATES/    # Reporting instructions
├── src/
│   ├── main.py            # Entry point
│   ├── llm_engine.py      # Groq integration & Prompts
│   ├── vector_store.py    # FAISS management
│   └── ...                # Core modules
├── .gitignore             # Safe defaults (.env excluded)
└── requirements.txt       # Dependencies
```

---

## ⚖️ Disclaimer

*Note: This is a prototype and not a production COREP engine. Decisions should be verified with official regulatory text and professional compliance advice.*

---

<p align="center">Made with ❤️ for Regulatory Specialists</p>
