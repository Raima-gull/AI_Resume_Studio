from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .routes import auth,resumes,ai,ats,cover_letters,pdf
app=FastAPI(title='AI Resume Studio API',version='1.0.0',description='AI-powered resume studio using local Ollama')
app.add_middleware(CORSMiddleware,allow_origins=[settings.frontend_origin],allow_credentials=True,allow_methods=['*'],allow_headers=['*'])
for r in [auth.router,resumes.router,ai.router,ats.router,cover_letters.router,pdf.router]: app.include_router(r)
@app.get('/api/health')
def health(): return {'status':'ok','service':'AI Resume Studio API'}
