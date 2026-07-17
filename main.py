from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import Routers
from backend.routes.auth import router as auth_router
from backend.routes.users import router as users_router
from backend.routes.transactions import router as transactions_router
from backend.routes.analytics import router as analytics_router
from backend.routes.budget import router as budget_router

# Create FastAPI App
app = FastAPI(
    title="Finance Tracker API",
    description="Personal Finance Tracker Backend using Firebase Firestore",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# ===========================
# CORS Configuration
# ===========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # Change to your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===========================
# Include Routers
# ===========================
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(transactions_router)
app.include_router(analytics_router)
app.include_router(budget_router)


# ===========================
# Root Endpoint
# ===========================
@app.get("/", tags=["Home"])
async def home():
    return {
        "status": "success",
        "message": "Finance Tracker Backend Running 🚀",
        "backend": "FastAPI",
        "database": "Firebase Firestore",
        "version": "1.0.0"
    }


# ===========================
# Health Check
# ===========================
@app.get("/health", tags=["Health"])
async def health():
    return {
        "status": "healthy",
        "api": "Running",
        "database": "Firebase Firestore"
    }


# ===========================
# API Information
# ===========================
@app.get("/info", tags=["Info"])
async def info():
    return {
        "application": "Finance Tracker",
        "backend": "FastAPI",
        "database": "Firebase Firestore",
        "authentication": "JWT",
        "developer": "Sricharan Rao",
        "version": "1.0.0"
    }


# ===========================
# Run Application
# ===========================
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "backend.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )