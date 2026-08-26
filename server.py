from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
import shutil
import os
import tempfile
from dynamic_insight_agent import DynamicInsightAgent

app = FastAPI(title="InsightRAG API Engine")

active_sessions = {}

@app.post("/upload")
async def upload_files(
    csv_file: UploadFile = File(None),
    text_file: UploadFile = File(None)
):
    csv_path = None
    text_content = None

    if csv_file:
        tmp_csv = tempfile.NamedTemporaryFile(delete=False, suffix=".csv")
        shutil.copyfileobj(csv_file.file, tmp_csv)
        tmp_csv.close()
        csv_path = tmp_csv.name

    if text_file:
        content = await text_file.read()
        text_content = content.decode("utf-8")

    agent = DynamicInsightAgent(csv_filepath=csv_path, text_content=text_content)
    active_sessions["current"] = agent

    return JSONResponse(status_code=200, content={"message": "Files processed and agent ready!"})

@app.post("/query")
async def process_query(question: str = Form(...)):
    agent = active_sessions.get("current")
    if not agent:
        return JSONResponse(status_code=400, content={"error": "Please upload files first."})

    response = agent.answer(question)
    return {"question": question, "answer": response}