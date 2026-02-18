from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .database import engine, Base
from .api import auth, products, orders
from .auth.jwt import get_current_user
from .config import settings
import os

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="Cloth E-commerce API",
    description="API for cloth e-commerce website with KHQR payment integration",
    version="1.0.0"
)

# Configure CORS
allowed_origins = [
    "http://localhost:3000", 
    "http://localhost:3001", 
    "http://localhost:3002"
]

# Add production frontend URLs when deployed
if os.getenv("ENVIRONMENT") == "production":
    allowed_origins.extend([
        "https://your-frontend-user.vercel.app",
        "https://your-frontend-admin.vercel.app"
    ])

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routers
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(orders.router)

@app.get("/")
def root():
    """Root endpoint"""
    return {"message": "Cloth E-commerce API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
