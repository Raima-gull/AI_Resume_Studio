from fastapi import APIRouter,Depends,HTTPException
from bson import ObjectId
from datetime import datetime,timezone
from ..database import resumes
from ..deps import current_user
from ..schemas.common import ResumeIn
router=APIRouter(prefix='/api/resumes',tags=['Resumes'])
def serialize(x): return {'id':str(x['_id']),'title':x['title'],'template':x.get('template','modern'),'accent_color':x.get('accent_color','#6846d9'),'data':x.get('data',{}),'created_at':x.get('created_at'),'updated_at':x.get('updated_at')}
@router.get('')
def list_resumes(user=Depends(current_user)): return [serialize(x) for x in resumes.find({'user_id':str(user['_id'])}).sort('updated_at',-1)]
@router.post('')
def create(payload:ResumeIn,user=Depends(current_user)):
 now=datetime.now(timezone.utc); doc=payload.model_dump()|{'user_id':str(user['_id']),'created_at':now,'updated_at':now}; r=resumes.insert_one(doc); doc['_id']=r.inserted_id; return serialize(doc)
@router.get('/{rid}')
def get(rid:str,user=Depends(current_user)):
 if not ObjectId.is_valid(rid): raise HTTPException(404,'Resume not found')
 x=resumes.find_one({'_id':ObjectId(rid),'user_id':str(user['_id'])})
 if not x: raise HTTPException(404,'Resume not found')
 return serialize(x)
@router.put('/{rid}')
def update(rid:str,payload:ResumeIn,user=Depends(current_user)):
 if not ObjectId.is_valid(rid): raise HTTPException(404,'Resume not found')
 doc=payload.model_dump()|{'updated_at':datetime.now(timezone.utc)}
 r=resumes.find_one_and_update({'_id':ObjectId(rid),'user_id':str(user['_id'])},{'$set':doc},return_document=True)
 if not r: raise HTTPException(404,'Resume not found')
 return serialize(r)
@router.delete('/{rid}')
def delete(rid:str,user=Depends(current_user)):
 if not ObjectId.is_valid(rid) or not resumes.delete_one({'_id':ObjectId(rid),'user_id':str(user['_id'])}).deleted_count: raise HTTPException(404,'Resume not found')
 return {'message':'Resume deleted'}
