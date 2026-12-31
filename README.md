# Local AI-Powered CRUD API

## Project Overview
A Python-based REST API built using FastAPI, SQLite, SQLAlchemy, and Ollama. It supports CRUD operations for notes and answers questions using a locally running Llama AI model.

## Technologies Used
- Python
- FastAPI
- Uvicorn
- SQLite
- SQLAlchemy
- Ollama
- Llama 3.2 (1B)
- Linux systemd

## Features
- Create, read, update, and delete notes.
- Ask questions using a locally hosted AI model.
- Save AI questions and answers in SQLite.
- Retrieve previous AI question history.
- Run the API as a Linux systemd service.
- Automatic service restart and logging.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/notes` | Create a note |
| GET | `/notes` | Get all notes |
| GET | `/notes/{note_id}` | Get one note |
| PUT | `/notes/{note_id}` | Update a note |
| DELETE | `/notes/{note_id}` | Delete a note |
| POST | `/ai/ask` | Ask the local AI |
| GET | `/ai/history` | Retrieve AI history |

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using:

```bash
pip install -r requirements.txt
```

4. Install and start Ollama.
5. Download the model:

```bash
ollama pull llama3.2:1b
```

6. Start the API:

```bash
uvicorn app.main:app --reload
```

## API Documentation

Open `http://127.0.0.1:8000/docs` in your browser.

## Database

SQLite stores notes and AI question history locally.

## Author
Praseeda Thirupathi
