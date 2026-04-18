from fastapi import FastAPI, Request
from app.analyzer import analyze_logs

app = FastAPI()

@app.post("/alert")
async def handle_alert(req: Request):
    data = await req.json()
    logs = data.get("logs", "")
    result = analyze_logs(logs)
    return {"analysis": result}
