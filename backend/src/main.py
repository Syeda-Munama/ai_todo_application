from fastapi import FastAPI
from src.api.tasks import router as tasks_router
from src.api.auth import router as auth_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Todo Web App API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Include auth and task API routes
app.include_router(auth_router, prefix="/api/v1", tags=["auth"])
app.include_router(tasks_router, prefix="/api/v1", tags=["tasks"])

@app.get("/")
def read_root():
    return {"message": "Todo Web App API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)