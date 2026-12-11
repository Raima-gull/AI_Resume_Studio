from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from bson import ObjectId
from .database import users
from .utils.security import decode_token
security=HTTPBearer(auto_error=False)
def current_user(creds: HTTPAuthorizationCredentials=Depends(security)):
    uid=decode_token(creds.credentials) if creds else None
    if not uid or not ObjectId.is_valid(uid): raise HTTPException(401,"Invalid or expired authentication token")
    user=users.find_one({"_id":ObjectId(uid)})
    if not user: raise HTTPException(401,"User no longer exists")
    return user
