from fastapi import FastAPI
from app.database import Base, engine
from app.routes import auth, two_factor, protected, health

Base.metadata.create_all(bind=engine)

app = FastAPI(title="2FA API")

app.include_router(auth.router)
app.include_router(two_factor.router)
app.include_router(protected.router)
app.include_router(health.router)
