import os
import uuid
import asyncio
import json
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from crewai import Crew, Process
from agents import reader, analyst, risk_expert, compliance
from task import extraction_task, analysis_task, risk_task, compliance_task

app = FastAPI(title="Financial Document Analyzer")


def run_crew(file_path: str, query: str):
    crew = Crew(
        agents=[reader, analyst, risk_expert, compliance],
        tasks=[extraction_task, analysis_task, risk_task, compliance_task],
        process=Process.sequential,
        verbose=True
    )
    return crew.kickoff(inputs={
        "file_path": file_path,
        "query": query
    })


@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}


@app.post("/analyze")
async def analyze_document_endpoint(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document")
):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")

    file_id = str(uuid.uuid4())
    os.makedirs("data", exist_ok=True)
    file_path = f"data/{file_id}_{file.filename}"

    try:
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(
            None,
            run_crew,
            file_path,
            query.strip()
        )

        if hasattr(result, "raw"):
            raw_output = result.raw
        else:
            raw_output = str(result)

        try:
            parsed_output = json.loads(raw_output)
        except Exception:
            parsed_output = {
                "summary": raw_output,
                "financial_metrics": {},
                "risk_analysis": [],
                "limitations": "Output could not be fully parsed as structured JSON.",
                "disclaimer": "This analysis is based only on the provided document and does not constitute financial advice."
            }

        return {
            "status": "success",
            "file_processed": file.filename,
            "analysis": parsed_output
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except Exception:
                pass


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)