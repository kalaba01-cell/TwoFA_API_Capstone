from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import User
from app.schemas import UserRegister, UserLogin, OTPVerify, MessageResponse
from app.extensions import hash_password, verify_password, verify_otp, create_jwt_token


router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register", response_model=MessageResponse)
def register(user: UserRegister, db: Session = Depends(get_db)):
    #Checking if the user exists 3
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="User exists")
    #Hash the password
    new_user = User(
        email=user.email,
        password_hash=hash_password(user.password)
    )
    #Save to database
    db.add(new_user)
    db.commit()
    #Return JSON
    return {"message": "Registered successfully"}

@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()

    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if user.is_2fa_enabled:
        return {"message": "2FA required", "user_id": user.id}

    return {"message": "Login successful"}

#OTP Verification
@router.post("/verify-otp")
def verify_otp_endpoint(data: OTPVerify, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not verify_otp(user, data.code):
        raise HTTPException(status_code=401, detail="Invalid code")

    #OTP correct -> return JWT token
    token = create_jwt_token({"user_id": user.id, "email": user.email})
    return {"message": "Login successful", "token": token}

