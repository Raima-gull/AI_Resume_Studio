from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from passlib.context import CryptContext
from ..config import settings
pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
def hash_password(value: str) -> str: return pwd.hash(value)
def verify_password(value: str, hashed: str) -> bool: return pwd.verify(value, hashed)
def create_token(user_id: str) -> str:
    exp=datetime.now(timezone.utc)+timedelta(minutes=settings.jwt_expire_minutes)
    return jwt.encode({"sub":user_id,"exp":exp},settings.jwt_secret,algorithm="HS256")
def decode_token(token: str):
    try: return jwt.decode(token,settings.jwt_secret,algorithms=["HS256"]).get("sub")
    except JWTError: return None
