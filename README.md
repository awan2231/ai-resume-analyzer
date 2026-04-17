# AI Resume Analyzer

An AI-powered resume analyzer built with FastAPI and Groq LLaMA 3.3 70B.

## Features
- Upload PDF or DOCX resume
- Get ATS score out of 100
- See strengths, weaknesses, missing keywords and suggestions

## Tech Stack
- Python, FastAPI, Groq API, LLaMA 3.3 70B
- HTML, CSS, JavaScript

## Setup

1. Clone the repo
2. Create a virtual environment
```bash
   python -m venv venv
   source venv/bin/activate
```
3. Install dependencies
```bash
   pip install fastapi uvicorn pdfplumber python-docx groq python-dotenv python-multipart
```
4. Copy `.env.example` to `.env` and add your API keys
```bash
   cp backend/.env.example backend/.env
```
5. Run the backend
```bash
   cd backend
   uvicorn main:app --reload
```
6. Open `frontend/index.html` in your browser

## API Keys
- Get Groq API key free at: https://console.groq.com