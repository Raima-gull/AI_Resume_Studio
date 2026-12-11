from fastapi import APIRouter, HTTPException, Depends
from bson import ObjectId
from datetime import datetime, timezone
from ..database import users
from ..schemas.common import RegisterIn,LoginIn
from ..utils.security import hash_password,verify_password,create_token
from ..deps import current_user
router=APIRouter(prefix="/api/auth",tags=["Authentication"])
@router.post('/register')
def register(payload:RegisterIn):
    email=payload.email.lower()
    if users.find_one({'email':email}): raise HTTPException(409,'An account with this email already exists')
    doc={'name':payload.name,'email':email,'password_hash':hash_password(payload.password),'created_at':datetime.now(timezone.utc)}
    result=users.insert_one(doc); return {'token':create_token(str(result.inserted_id)),'user':{'id':str(result.inserted_id),'name':doc['name'],'email':email}}
@router.post('/login')
def login(payload:LoginIn):
    user=users.find_one({'email':payload.email.lower()})
    if not user or not verify_password(payload.password,user['password_hash']): raise HTTPException(401,'Incorrect email or password')
    return {'token':create_token(str(user['_id'])),'user':{'id':str(user['_id']),'name':user['name'],'email':user['email']}}
@router.get('/me')
def me(user=Depends(current_user)): return {'id':str(user['_id']),'name':user['name'],'email':user['email']}
