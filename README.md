# AI Resume Studio

A full-stack resume builder starter application with React/Vite, FastAPI, MongoDB, local Ollama generation, ATS-style PDF analysis, six PDF template identifiers, and ReportLab exports.

## Features
- Email/password registration and login, bcrypt password hashing, JWT protected API and ownership-scoped documents.
- Resume CRUD, editable resume sections, live simplified preview, duplication and PDF download.
- Local Ollama content generation for summaries, experience rewrites, skill suggestions and cover-letter drafts. There is no fake AI fallback.
- PDF text extraction with PyMuPDF and heuristic ATS-style estimated compatibility scoring, keyword comparison and recommendations.
- Cover letter generation, saved history and PDF export.
- Six distinct template identifiers/styles; PDF exports use template-specific alignment/accent configuration, with a clean print-friendly layout.
- Responsive React dashboard and landing page.

## Requirements
- Python 3.10+ (3.12 recommended)
- Node.js 20+
- MongoDB Community Server or MongoDB Atlas connection
- Ollama installed locally for AI features

## 1. Configure MongoDB and backend
Open a terminal:

```bash
cd AI_Resume_Studio/backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env  # Windows CMD; use cp on macOS/Linux
```
Edit `.env`: set `MONGODB_URL`, `DATABASE_NAME`, a long random `JWT_SECRET`, `FRONTEND_ORIGIN`, `OLLAMA_URL`, and `OLLAMA_MODEL`. Never commit `.env`.

Run MongoDB locally (default URI is `mongodb://localhost:27017`) or use your Atlas connection string. The app creates its collections and indexes as needed.

Start API:

```bash
uvicorn app.main:app --reload --port 8000
```
API docs: http://localhost:8000/docs
Health check: http://localhost:8000/api/health

## 2. Configure local AI
Install Ollama from https://ollama.com/download, then in a terminal:

```bash
ollama pull llama3.2:3b
ollama serve
```
If Ollama runs on another machine/container, update `OLLAMA_URL` in backend `.env` and ensure the backend can reach it. Match `OLLAMA_MODEL` to the downloaded model. AI endpoints return HTTP 503 with a clear message if Ollama is unavailable. Model quality and speed depend on your hardware.

## 3. Start frontend
In a second terminal:

```bash
cd AI_Resume_Studio/frontend
npm install
npm run dev
```
Open http://localhost:5173. The default API URL is `http://localhost:8000/api`. To change it, create `frontend/.env` with `VITE_API_URL=http://localhost:8000/api` and restart Vite.

## Security notes
- Set a unique, high-entropy `JWT_SECRET` before use.
- Use HTTPS, secure deployment secrets, a production MongoDB user with least privilege, and a restrictive CORS origin in production.
- Configure reverse proxy/body limits and malware scanning for public file uploads. PDF uploads are size-limited and PDF-only.
- This is a functional development foundation, not a security-audited production SaaS. Add rate limiting, email verification, password reset, CSRF strategy if using cookies, audit logging, backups and monitoring before public launch.

## ATS score disclaimer
The score is a heuristic estimate based on detectable sections, text length/readability proxy and job-description keyword overlap. It is not an actual employer ATS, does not assess every parsing rule, and does not guarantee an interview or passing an ATS. Use suggestions only when accurate for your background.

## Important implementation notes
- Resume data is stored per authenticated user. A user cannot retrieve another user's resume by changing an ID.
- AI outputs are drafts and must be reviewed. The prompt instructs the local model not to invent experience, metrics, qualifications or achievements; AI output can still be inaccurate, so verify it.
- ATS extraction currently expects a text-based PDF. Scanned image-only PDFs need OCR, which is not included.
- Template selection is stored with each resume and passed into PDF generation. The PDF renderer provides a shared content hierarchy with template-specific styling/alignment; a future design pass can deepen layout differences for all six templates.
- Some resume editor sections are intentionally represented as flexible structured fields. Add further field-level controls as needed for your exact workflow.

## Project structure
```
AI_Resume_Studio/
  backend/app/{routes,services,schemas,utils}/
  frontend/src/{components,pages,layouts,services,context,utils}/
  README.md
  .env.example
```
