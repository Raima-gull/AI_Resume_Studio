from fastapi import APIRouter,Depends,HTTPException,UploadFile,File,Form
from datetime import datetime,timezone
import fitz
from ..deps import current_user
from ..database import resume_analyses
from ..services.ats_service import analyze
from ..config import settings
router=APIRouter(prefix='/api/ats',tags=['ATS Analyzer'])
@router.post('/analyze')
async def analyze_upload(file:UploadFile=File(...),job_description:str=Form(''),user=Depends(current_user)):
    if file.content_type!='application/pdf': raise HTTPException(415,'Please upload a PDF file')
    raw=await file.read()
    if len(raw)>settings.max_upload_mb*1024*1024: raise HTTPException(413,'PDF exceeds upload size limit')
    try:
        doc=fitz.open(stream=raw,filetype='pdf'); text='\n'.join(p.get_text() for p in doc)
    except Exception: raise HTTPException(400,'Could not read this PDF')
    if not text.strip(): raise HTTPException(400,'No selectable text found. Please upload a text-based PDF.')
    result=analyze(text,job_description); result['id']=str(resume_analyses.insert_one({'user_id':str(user['_id']),'filename':file.filename,'result':result,'created_at':datetime.now(timezone.utc)}).inserted_id)
    return result
@router.get('/history')
def history(user=Depends(current_user)):
    return [{'id':str(x['_id']),'filename':x.get('filename'),'result':x['result'],'created_at':x.get('created_at')} for x in resume_analyses.find({'user_id':str(user['_id'])}).sort('created_at',-1).limit(30)]
