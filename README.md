# Outreach Automation – Full Project Documentation

## Overview

Outreach Automation is a full‑stack AI‑assisted system designed to streamline professional outreach. The application takes basic user inputs (name, company, mentor email, outreach stage) and automatically:

* Identifies the company’s domain
* Generates realistic corporate email ID guesses
* Ranks those guesses by confidence
* Produces structured, week‑aware outreach email content
* Creates a mailto‑safe link for direct use in email clients

The system is built with a **Next.js + Tailwind CSS frontend** and a **FastAPI + LangChain + Hugging Face backend**, following modern best practices for environment isolation, model loading, and API design.

This document explains the project end‑to‑end: architecture, setup, configuration, pipeline logic, and operational considerations.

---
## Tech Stack

- Backend: Python (FastAPI, local LLMs)
- Frontend: TypeScript (Next.js)
- Models: Locally hosted language models

---

## System Architecture

```
Client (Next.js UI)
        |
        |  POST /api/generate-email
        v
FastAPI Backend
        |
        |-- Company domain discovery (SerpAPI)
        |-- Email ID pattern generation (LLM)
        |-- Rule‑based email confidence scoring
        |-- Outreach email generation (week‑based)
        |-- Mailto link construction (To / CC / BCC)
        v
JSON Response → Frontend
```

Key architectural principles:

* Clear separation of frontend and backend concerns
* One‑time model loading at application startup
* No global Python package usage (virtual environment enforced)
* Mailto‑safe constraints to avoid client‑side failures

---

## Project Structure

```
outreach-automation/
│
├── backend/
│   ├── backend.py          # FastAPI application and LLM pipeline
│   └── .env                # Environment variables (not committed)
│
├── frontend/
│   ├── app/
│   │   ├── layout.tsx      # Global layout, fonts, analytics
│   │   └── page.tsx        # Main user interface
│   ├── styles/
│   │   └── globals.css     # Tailwind configuration and design tokens
│   └── package.json
│
├── OA/                     # Python virtual environment (ignored)
├── README.md
└── .gitignore
```

---

## Environment Configuration

All secrets are managed via environment variables.

Create a file at `backend/.env`:

```env
SERPAPI_API_KEY=your_serpapi_key
HUGGINGFACE_TOKEN=your_huggingface_token
```

Notes:

* `.env` files must never be committed
* Hugging Face authentication is required for model access
* No API keys are exposed to the frontend

---

## Backend Setup

### Python Version

The backend **must** run on **Python 3.12**. This version is the most stable and fully supported across LangChain, Transformers, Torch, and FastAPI.

```bash
brew install python@3.12
```

---

### Virtual Environment

From the project root:

```bash
python3.12 -m venv OA
source OA/bin/activate
```

Verification:

```bash
python --version
# Python 3.12.x
```

---

### Backend Dependencies

Install all backend dependencies inside the virtual environment:

```bash
pip install \
  requests \
  python-dotenv \
  langchain-core \
  langchain-huggingface \
  transformers \
  torch \
  accelerate \
  fastapi \
  uvicorn \
  pydantic
```

`accelerate` is required because the model uses `device_map="auto"` for device placement.

---

### Hugging Face Authentication

Authenticate once per machine:

```bash
huggingface-cli login
```

A token with read access is sufficient.

---

## Language Model Configuration

This project uses **one local Hugging Face model** for both email ID generation and outreach text generation.

Design decisions:

* The model is loaded **once at application startup**
* The same model instance is reused across all requests
* Model initialization is never performed inside API endpoints

This approach avoids long request times, excessive memory usage, and apparent request hangs.

---

## Backend Execution

Start the API server:

```bash
cd backend
uvicorn backend:app --reload
```

Expected output:

```
Application startup complete.
```

The API will be available at:

```
http://127.0.0.1:8000
```

---

## Frontend Setup

### Dependencies

From the `frontend` directory:

```bash
npm install
npm install next react react-dom
npm install tailwindcss tw-animate-css
npm install -D postcss autoprefixer
npm install @vercel/analytics
```

---

### Styling and Design System

The frontend uses:

* Tailwind CSS for layout and utilities
* Custom OKLCH‑based color tokens
* IBM Plex Sans and IBM Plex Mono for body and code text
* Bebas Neue for display typography
* Grid and noise overlays for editorial styling

All global styling is defined in `globals.css`. fileciteturn0file0

---

### Running the Frontend

```bash
npm run dev
```

The application will be available at:

```
http://localhost:3000
```

---

## API Contract

### Endpoint

`POST /api/generate-email`

### Request Body

```json
{
  "fullName": "Jane Doe",
  "companyName": "Example Corp",
  "mentorId": "mentor@example.com",
  "week": "1"
}
```

### Response

```json
{
  "emailContent": "...",
  "mailtoLink": "mailto:...",
  "emailGuesses": ["a@company.com", "b@company.com"],
  "success": true,
  "message": "Email generated successfully"
}
```

---

## Email Guessing and Ranking Logic

1. The model generates multiple realistic corporate email formats
2. Each guess is scored using deterministic rules:

   * First/last name presence
   * Initial‑based patterns
   * Penalties for digits and separators
3. The highest‑scoring email is selected as the primary recipient
4. Remaining high‑confidence guesses are placed in BCC

This hybrid LLM + rule‑based approach improves reliability over pure generation.

---

## Mailto Safety Design

To ensure compatibility across email clients:

* Only one address is placed in the `To` field
* Mentor email is placed in `CC`
* Additional guesses are placed in `BCC`
* Email body is shortened for URL safety

This prevents mail client crashes and URL length errors.

---

## Common Operational Issues

### Requests appear to hang

* Model loading is occurring at startup
* Initial startup may take longer on first run
* Requests are fast after startup completes

### Gated model errors

* Ensure `huggingface-cli login` has been run

### pip installation errors

* Ensure the virtual environment is activated
* Never install Python packages globally

---

## Security Considerations

* API keys are stored only in environment variables
* Backend enforces CORS restrictions
* No secrets are exposed to the frontend

---

## Extensibility

Potential future improvements include:

* Background inference workers
* Response streaming
* Persistent outreach tracking
* OAuth‑based email sending
* Containerized deployment

---

## Summary

This project demonstrates a production‑oriented approach to AI‑assisted automation:

* Clean separation of concerns
* Safe Python environment management
* Efficient local model usage
* Practical constraints around email clients

The documentation is intended to allow any developer to clone, run, understand, and extend the system without additional guidance.
