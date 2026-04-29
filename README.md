# 🧠 Personal Memory Engine

**Personal Memory Engine** is a local, privacy-first Retrieval-Augmented Generation (RAG) system tailored for your personal notes and files. It allows you to search through your local files—like Markdown notes, text documents, PDFs, and even images—using natural language. 

All processing, embedding, and answering is done entirely offline on your machine using [Ollama](https://ollama.com/), ensuring your personal data never leaves your computer.

## ✨ Features

- **Local & Private:** Everything runs offline on your machine using Ollama and ChromaDB.
- **Natural Language Search:** Ask questions about your notes like you would ask a person (e.g., *"What did I write about focus last year?"*).
- **Auto-Ingestion (Watcher):** Run a background script that monitors your notes folder (like an Obsidian vault) and automatically indexes new or modified files.
- **Multi-Format Support:** Ingests Markdown (`.md`), text (`.txt`), PDFs (`.pdf`), and images (`.png`, `.jpg`, `.jpeg` via OCR/Vision).
- **Quick Notes:** Jot down thoughts directly from the web interface to save them to your memory instantly.
- **Transparent Sourcing:** See exactly which "memory fragments" the AI used to generate its answer, complete with relevance scores and file paths.

## 🛠️ Tech Stack

- **Vector Database:** ChromaDB
- **LLM / Embeddings:** Ollama (`nomic-embed-text` for embeddings, `llama3.1:8b` or `mistral` for answers, `llava` for vision)
- **Frontend / UI:** Streamlit
- **File Processing:** Watchdog (folder monitoring), PyPDF (PDFs), Tesseract/Pillow (Images)

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
1. **Python 3.8+**
2. **[Ollama](https://ollama.com/)** (Running on your machine)
3. **Tesseract OCR** (Required if you want to ingest images).

### Pull required Ollama models

Open your terminal and pull the necessary models for the engine to work:

```bash
# Required: For generating vector embeddings
ollama pull nomic-embed-text

# Required: The core language model for answering questions
ollama pull llama3.1:8b  # or 'ollama pull mistral'

# Optional: Only if you want to process and search images
ollama pull llava
```

## 🚀 Installation

1. **Clone the repository or navigate to the directory:**
   ```bash
   cd Memory-Search-main
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Configuration

All settings are centralized in `config.py`. You can adjust:
- `WATCH_FOLDER`: The directory where your notes are stored (e.g., `"./data/notes"` or `"C:/Users/YourName/Documents/Obsidian"`).
- `LLM_MODEL`: The Ollama model you wish to use (default: `"llama3.1:8b"`).
- Chunking settings (`CHUNK_SIZE`, `CHUNK_OVERLAP`) to control how your documents are split.

## 🏃‍♂️ Usage

### 1. The Web Interface
To launch the search engine interface, run:
```bash
streamlit run app.py
```
This will open a browser window at `http://localhost:8501`. From here, you can manually ingest folders, upload single files, write quick notes, and ask questions.

### 2. The Auto-Ingestion Watcher
To have the engine automatically index notes as you write them (perfect for Obsidian or Logseq users), run the watcher in a separate terminal:
```bash
python watcher.py
```
*Note: You can pass a specific folder path as an argument like `python watcher.py /path/to/my/notes`, otherwise it defaults to the `WATCH_FOLDER` defined in `config.py`.*

## 📂 Project Structure

- `app.py`: The Streamlit web interface.
- `config.py`: Centralized configuration file.
- `ingest.py`: Core logic for chunking files, getting embeddings, and saving to ChromaDB.
- `query.py`: Logic for retrieving relevant chunks and generating answers via Ollama.
- `watcher.py`: Background script to monitor a folder for changes.
- `data/`: Default folder for storing ChromaDB vectors and local notes.
