from typing import Dict

from fastapi import FastAPI

app = FastAPI(title="Viral Video AI API")


@app.get("/")
def read_root() -> Dict[str, str]:  # Chỉ định rõ Key là str, Value là str
    return {"message": "API Gateway is Online"}


@app.get("/health")
def health_check() -> Dict[str, str]:
    return {"status": "healthy"}