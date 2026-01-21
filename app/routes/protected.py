from fastapi import APIRouter, Depends
from app.security import get_current_user

router = APIRouter(prefix="/protected", tags=["Protected"])

@router.get("/")
def protected_route(user_id: int = Depends(get_current_user)):
    return {"message": "Access Granted", "user_id": user_id}

