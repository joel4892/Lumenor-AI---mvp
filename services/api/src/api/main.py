cat > services/api/src/api/main.py <<'PY'
from fastapi import FastAPI
from pathlib import Path

app = FastAPI(title="Lumenor API")

@app.get("/")
async def root():
    # read repo-level VERSION if present
    version_file = Path(__file__).resolve().parents[3] / "VERSION"
    version = version_file.read_text().strip() if version_file.exists() else "0.0.0"
    return {"status": "ok", "version": version}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)
PY
touch services/api/src/api/__init__.py