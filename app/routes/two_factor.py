from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import random

from app.database import SessionLocal
from app.models import OTP
from app.schemas import OTPVerify
from app.extensions import create_access_token

router = APIRouter(prefix="/2fa", tags=["2FA"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/send")
def send_otp(user_id: int, db: Session = Depends(get_db)):
    code = str(random.randint(100000, 999999))
    expires = datetime.utcnow() + timedelta(minutes=5)

    otp = OTP(user_id=user_id, code=code, expires_at=expires)
    db.add(otp)
    db.commit()

    return {"otp": code}  # ⚠️ testing only

@router.post("/verify")
def verify_otp(data: OTPVerify, db: Session = Depends(get_db)):
    otp = db.query(OTP).filter(
        OTP.user_id == data.user_id,
        OTP.code == data.code
    ).first()

    if not otp or otp.expires_at < datetime.utcnow():
        raise HTTPException(401, "Invalid or expired OTP")

    db.delete(otp)
    db.commit()

    token = create_access_token({"sub": str(data.user_id)})
    return {"access_token": token}
