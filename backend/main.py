from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from database import db
from routers import auth, stripe, audio, export

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await db.connect()
    yield
    # Shutdown
    await db.disconnect()

app = FastAPI(title="DocSay API", version="0.1.0", lifespan=lifespan)

# Configure CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(stripe.router, prefix="/api/stripe", tags=["billing"])
app.include_router(audio.router, prefix="/api/audio", tags=["audio"])
app.include_router(export.router, prefix="/api/export", tags=["export"])

@app.get("/api/health")
async def health_check():
    return {"status": "ok", "message": "DocSay backend is running"}
