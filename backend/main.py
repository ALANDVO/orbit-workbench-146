from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
from pathlib import Path

app = FastAPI()

class TextInput(BaseModel):
    text: str

@app.get("/")
async def root() -> Dict[str, str]:
    """
    Returns API metadata and available endpoints.
    """
    return {
        "name": "orbit-workbench-146 API",
        "version": "1.3.0",
        "health": "/health",
        "summarize": "/summarize (POST)",
        "summarize_strict": "/summarize/strict (POST)",
        "version": "/version",
    }

@app.get("/health")
async def health() -> Dict[str, str]:
    return {"status": "ok"}

@app.post("/summarize")
async def summarize(input: TextInput) -> Dict[str, int]:
    """
    Returns the word count of the input text.
    """
    word_count = len(input.text.split())
    return {"word_count": word_count}

@app.post("/summarize/strict")
async def summarize_strict(input: TextInput) -> Dict[str, int]:
    """
    Returns the word count, raising 422 if text is empty or whitespace-only.
    """
    if not input.text.strip():
        raise HTTPException(status_code=422, detail="text must not be empty or whitespace")
    word_count = len(input.text.split())
    return {"word_count": word_count}

@app.get("/version")
async def version() -> Dict[str, str]:
    """
    Returns the application version.
    """
    version_path = Path(__file__).resolve().parent.parent / "VERSION"
    with open(version_path) as f:
        ver = f.read().strip()
    return {"version": ver}

@app.get("/status")
async def status() -> Dict[str, str]:
    """
    Returns combined health and version status.
    """
    return {"status": "ok", "version": (Path(__file__).resolve().parent.parent / "VERSION").read_text().strip()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
