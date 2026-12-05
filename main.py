from fastapi import FastAPI

app = FastAPI(title="Elcan AI Server")

@app.get("/")
def home():
    return {
        "server": "Elcan-AI",
        "status": "Aktivdir",
        "message": "Salam! Mən Elcan AI-yam."
    }

@app.get("/health")
def health():
    return {"status": "online"}