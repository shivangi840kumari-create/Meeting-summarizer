# Meeting Summarizer

An AI-powered application that converts meeting audio into a transcript, summary, key decisions, and action items.

## Features

* Upload meeting audio
* Automatic speech-to-text transcription
* AI-generated meeting summary
* Key decision extraction
* Action item generation
* React frontend
* FastAPI backend
* Docker support

## Tech Stack

* Frontend: React.js, Vite
* Backend: Python, FastAPI
* ASR: Whisper / ASR API
* LLM: Groq / LLM API
* Docker and Docker Compose

## Workflow

```text
Audio File
    ↓
Frontend
    ↓
FastAPI Backend
    ↓
ASR / Whisper
    ↓
Transcript
    ↓
LLM
    ↓
Summary + Decisions + Action Items
```

## Project Structure

```text
meeting-summarizer/
├── backend/
├── frontend/
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Setup

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Create `.env` files using the provided `.env.example` files and add your API credentials.

## Docker

```bash
docker-compose up --build
```

## LLM Prompt

The LLM analyzes the transcript and generates:

* Meeting summary
* Key decisions
* Important discussion points
* Action items

The system is instructed not to invent information that is not present in the transcript.

## Input

Supported audio formats include MP3, WAV, M4A, and WebM.

## Security

API keys and `.env` files are not included in the repository.

## Author

Shivangi Kumari

MCA, Vellore Institute of Technology
