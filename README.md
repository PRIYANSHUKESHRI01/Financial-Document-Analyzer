# Financial Document Analyzer (CrewAI + FastAPI)

## 0. Assignment Context
This submission addresses the AI Internship Debug Challenge. The original repository intentionally contained deterministic bugs and unsafe prompt patterns. The objective was to stabilize runtime behavior, correct broken integrations, and redesign prompts and tasks to ensure safe, grounded, and compliant financial analysis with structured outputs.

Scope of refactoring:
- Debug deterministic failures (LLM init, loader, wiring, kickoff inputs, async misuse).
- Eliminate unsafe prompts (hallucinated advice, fake URLs, speculative language).
- Enforce structured JSON outputs and introduce a compliance validation layer.

## 1. Project Overview
A production-ready, multi-agent financial document analysis API. It ingests a PDF (e.g., corporate reports, earnings updates), extracts text, analyzes factual financial metrics, assesses risks explicitly mentioned in the document, and returns a structured JSON report with compliance safeguards. Built with a CrewAI sequential multi-agent architecture and a FastAPI backend.

## 2. Original Issues Identified

### A) Deterministic Bugs
- Undefined LLM initialization leading to runtime failures.
- Broken PDF loader and missing imports.
- Incorrect tool wiring and decorator misuse.
- Naming conflicts in FastAPI routes and functions.
- Incorrect kickoff input schema for Crew.
- Uploaded file not used by the analysis pipeline.
- Async misuse and weak error handling paths.

### B) Prompt Engineering / Safety Issues
- Prompts encouraging fabrication and hallucinated data.
- Instructions to generate fake URLs and unsafe investment advice.
- Speculative and dramatic language unsuitable for financial systems.
- Lack of structured output requirements.
- No compliance/validation guard to prevent unsafe responses.

## 3. Before vs After Refactoring

Before:
- Hallucinated outputs detached from the document
- Fake URL generation
- Unsafe financial advice and speculative language
- Broken tool usage and loader failures
- No structured output contract
- No compliance validation

After:
- Fully grounded, document-only analysis
- Structured JSON outputs enforced across tasks
- Compliance guard agent validating safety and schema
- Strict non-fabrication policy and zero-temperature LLM
- Deterministic runtime stability and proper error handling
- Safe prompt design aligned with financial domain needs

## 4. Fixes Implemented
- Proper ChatOpenAI initialization with environment-based configuration and temperature set to 0 for factuality.
- Replaced broken PDF loader with PyPDFLoader; added file existence checks and error handling.
- Corrected tool registration using a proper @tool decorator.
- Enforced a sequential Crew process with clear, chained task contexts.
- Strict, JSON-structured outputs across tasks with explicit “Not available in document” policy.
- Introduced a Compliance Guard agent to validate content, disclaimers, and formatting.
- Cleaned and stabilized FastAPI endpoints, including content-type validation and safe async execution via executor.
- Hardened error handling and ensured consistent, valid JSON is always returned.

## 5. Final Architecture

Pipeline:

PDF Upload → Reader Agent → Financial Analyst → Risk Assessment Specialist → Compliance Guard → Structured JSON Output

- Reader Agent: Extracts and cleans raw text from the PDF using a robust loader.
- Financial Analyst: Extracts factual metrics (revenue, expenses, net income, growth) strictly from document text and marks missing data as “Not available in document”.
- Risk Assessment Specialist: Identifies only risks explicitly mentioned in the document and cites their source context when possible.
- Compliance Guard: Validates that outputs are factual, non-speculative, and conform to the required JSON schema with the disclaimer.

## 6. Safety and Reliability Improvements
- Removed all hallucination/fabrication instructions and unsafe advice patterns.
- Enforced explicit “Not available in document” for missing data.
- Prohibited speculative or guaranteed investment advice.
- Restricted risk assessment to items present in the document.
- Enforced a strict output JSON structure validated at the final step.

## 7. Setup Instructions

1) Clone the repository
```bash
git clone <your-repo-url>
cd financial-document-analyzer-debug
```

2) Create and activate a virtual environment
```bash
python -m venv .venv
# Windows PowerShell
. .\.venv\Scripts\Activate
# macOS/Linux (bash/zsh)
source .venv/bin/activate
```

3) Install requirements
```bash
pip install -r requirements.txt
```

4) Configure environment
- Set OPENAI_API_KEY in your environment or a local .env file (supported but not committed).
- Optional: OPENAI_MODEL_NAME (defaults are set for stable, factual behavior).

Windows (PowerShell):
```bash
$Env:OPENAI_API_KEY = "sk-..."
```

macOS/Linux:
```bash
export OPENAI_API_KEY="sk-..."
```

5) Run the API
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

6) Open interactive docs
- Visit http://localhost:8000/docs

## 8. API Documentation

Endpoint: POST /analyze

Request (multipart/form-data):
- file: PDF file (required; must be application/pdf)
- query: Optional analysis hint (string). The pipeline stays document-grounded.

Response: Structured JSON
```json
{
	"status": "success",
	"analysis": {
		"summary": "...",
		"financial_metrics": {
			"revenue": "...",
			"expenses": "...",
			"net_income": "...",
			"growth": "..."
		},
		"risk_analysis": [
			{ "risk": "...", "impact": "...", "source_reference": "..." }
		],
		"limitations": "...",
		"disclaimer": "This analysis is based only on the provided document and does not constitute financial advice."
	},
	"file_processed": "sample.pdf"
}
```

## 9. Testing and Validation
- Tested with both financial and non-financial PDFs to validate safe handling.
- Verified missing data is reported as "Not available in document" without fabrication.
- Confirmed no fabricated metrics or references are produced by the pipeline.
- Validated final JSON structure and field presence across responses.

## 10. Future Improvements (Bonus Readiness)
- Redis/Celery queue integration for asynchronous workloads.
- Database logging (MongoDB/Postgres) for auditability and analytics.
- Rate limiting and authentication for production security.
- Comprehensive audit logging and traceability.
- Background processing and job orchestration for long-running analyses.

## 11. Engineering Reflection
- Hallucination is a compliance and operational risk in finance; outputs must be strictly grounded in provided documents.
- Prompt engineering is system architecture: constraints, roles, and tasks directly shape safety and reliability.
- Structured outputs are essential for downstream systems, enabling validation, monitoring, and deterministic integrations.
- A defensive architecture with a dedicated compliance agent reduces risk and enforces non-fabrication and disclaimers.
- Grounding policies (zero-temperature, tool usage, explicit "Not available in document") are critical in production AI systems.
