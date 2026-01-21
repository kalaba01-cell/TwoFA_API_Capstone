from pydantic import BaseModel, EmailStr, constr

class UserRegister(BaseModel):
    email: EmailStr
    password: constr(min_length=6, max_length=72)

class UserLogin(BaseModel):
    email: EmailStr
    password: constr(min_length=6, max_length=72)

class OTPVerify(BaseModel):
    user_id: int
    code: str

class MessageResponse(BaseModel):
    message: str
