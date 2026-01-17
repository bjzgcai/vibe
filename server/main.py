from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import projects, files, ai, preview

app = FastAPI(
    title="Vibe Coding API",
    description="Backend API for Vibe Coding - A web-based coding platform powered by Claude AI",
    version="1.0.0"
)

# CORS middleware to allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(projects.router)
app.include_router(files.router)
app.include_router(ai.router)
app.include_router(preview.router)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Vibe Coding API",
        "docs": "/docs",
        "version": "1.0.0"
    }

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
