from fastapi import FastAPI
from .routes import router
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title = "ai code refactoring tool",
    description = " backend for automatic code refac",
    version = "1.0"
)

app.include_router(router)

@app.get("/")
def home():
    return {"message" : "AI refact api running "}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)