from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt
import os
import time


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")
ALGORITHM = "HS256"

def hash_password(password: str) -> str:
    #Truncate the password to 72 bytes for bcrypt
    truncated = password.encode("utf-8")[:72]
    return pwd_context.hash(truncated)

def verify_password(password: str, hashed: str) -> bool:
    truncated = password.encode("utf-8")[:72]
    return pwd_context.verify(truncated, hashed)

def create_access_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(minutes=30)
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

otp_store = {}

def generate_otp(user_id: int):
    import random
    otp = str(random.randint(100000, 999999))
    expiry = time.time() + 300 #OTP valid for 5 minutes
    otp_store[user_id] = (otp, expiry)
    return otp

def verify_otp(user, code: str):
    record = otp_store.get(user.id)
    if not record:
        return False
    otp, expiry = record
    if time.time() > expiry:
        return False #Expired
    return otp == code

def create_jwt_token(data: dict, expires_minutes: int = 30):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expires_minutes)
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token