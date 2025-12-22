
# LLM-Powered Document Search Tool - DocuMind

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/downloads/)

A powerful tool to upload multiple documents (**PDF, TXT, DOCX**), perform semantic search with **vector embeddings**, and get smart answers via **GPT-4o**.

---

## Features

- Upload **multiple files** (`.pdf`, `.txt`, `.docx`)
- Automatic **text splitting** into manageable chunks
- Converts text into **vector embeddings** using SentenceTransformers
- Performs **semantic similarity search** (cosine similarity)
- Uses **GPT-4o** to generate contextual answers
- Fast, modular, and easy to extend

---

## Tech Stack

| Component         | Technology                          |
|-------------------|-------------------------------------|
| UI                | [Gradio](https://gradio.app/)       |
| Text Embeddings   | SentenceTransformers (MiniLM)       |
| LLM Answering     | GPT-4o (via API)                    |
| Search Algorithm  | Cosine Similarity (`scikit-learn`)  |
| PDF/Text Parsing  | PyPDF2, python-docx                 |


---

## Workflow

1. **User uploads** one or more documents via Gradio UI.
2. `file_loader.py` loads content based on extension (`.pdf`, `.docx`, `.txt`).
3. `text_splitter.py` splits text into manageable chunks (e.g., 300 words).
4. `embedder.py` generates vector embeddings for all chunks.
5. `vector_store.py` compares user query (embedded) with chunks via cosine similarity.
6. Top 3 most relevant chunks are selected.
7. `llm_answer.py` sends those chunks and the query to the LLM API (OpenAI GPT-4o).
8. GPT-4o generates a **smart, relevant answer**.
9. Results are displayed beautifully in the Gradio UI.

---

## 🚧 Installation & Usage

### Requirements

- Python 3.10
- OpenAI API Key (for GPT-4o)
- [Gradio](https://gradio.app/)
- [SentenceTransformers](https://www.sbert.net/)
- [PyPDF2](https://github.com/py-pdf/pypdf), [python-docx](https://python-docx.readthedocs.io/)
- [scikit-learn](https://scikit-learn.org/)

### Setup

```bash
git clone [https://github.com/YOUR_USERNAME/llm_search_tool.git](https://github.com/rutikbj/LLM-Powered-Document-Search-Tool---DocuMind)
cd llm_search_tool
pip install -r requirements.txt
```
##  Environment Variables
Create a .env file in the project root to configure your API and model settings.

Example:
```bash
LLM_API_KEY=your-api-key-here
LLM_MODEL_NAME=gpt-4o
LLM_BASE_URL=https://api.openai.com/v1/
LLM_OPEN_API_VERSION=2024-06-13-preview
```
Make sure to set your credentials before running the UI.
### Run the Gradio UI

```bash
python run_ui.py
```



## 📝 License

This project is [MIT Licensed](LICENSE).



## 🏁 Getting Started

1. Clone the repository:

    ```bash
    git clone https://github.com/yourusername/llm_search_tool.git
    cd llm_search_tool
    ```

2. Install dependencies:

    ```bash
    pip install -r requirements.txt
    ```

3. Set your OpenAI API key as an environment variable:

    ```bash
    export OPENAI_API_KEY='your-api-key'
    ```

4. Launch the UI:

    ```bash
    python run_ui.py
    ```

