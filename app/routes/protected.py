from fastapi import APIRouter

router = APIRouter(prefix="/protected", tags=["Protected"])

@router.get("/")
def protected():
    return {"message": "You accessed a protected route"}
