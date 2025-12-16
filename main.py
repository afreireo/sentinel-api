from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from scanner import SecurityScanner

app = FastAPI(
    title="Sentinel OSINT API",
    description="API de auditoría pasiva de seguridad web.",
    version="1.0.0"
)

# Modelo de entrada para validación automática
class TargetRequest(BaseModel):
    url: str

@app.get("/")
def read_root():
    return {"status": "online", "usage": "Send POST to /scan with {'url': 'target.com'}"}

@app.post("/scan")
def scan_target(target: TargetRequest):
    try:
        scanner = SecurityScanner(target.url)
        report = scanner.quick_scan()
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
