from crewai import Task
from agents import reader, analyst, risk_expert, compliance


# Task 1: Extract full text from uploaded PDF
extraction_task = Task(
    description="""
Use the pdf_reader_tool to extract the complete text from the PDF located at {file_path}.
Return the cleaned raw text.
Do not summarize.
Do not interpret.
Only return extracted document content.
""",
    expected_output="""
Full cleaned text extracted from the PDF file.
""",
    agent=reader,
    async_execution=False
)


# Task 2: Extract financial metrics from document text
analysis_task = Task(
    description="""
Analyze the extracted financial document text.
Extract the following metrics strictly from the document:

- Revenue
- Expenses
- Net Income
- Growth Trends (if mentioned)

Rules:
- Use only information present in the document.
- If a metric is missing, explicitly state: "Not available in document".
- Do not fabricate numbers.
- Do not assume values.
- Do not provide financial advice.

Return output in valid JSON format.
""",
    expected_output="""
{
  "revenue": "...",
  "expenses": "...",
  "net_income": "...",
  "growth_trends": "...",
  "notes": "State clearly if any data is missing"
}
""",
    agent=analyst,
    context=[extraction_task],
    async_execution=False
)


# Task 3: Identify risks mentioned in document
risk_task = Task(
    description="""
Identify risks explicitly mentioned in the document text.

Rules:
- Only report risks that are directly stated in the document.
- Do not exaggerate.
- Do not speculate.
- Do not invent risks.
- Provide short explanation of impact if mentioned.

Return output in valid JSON format.
""",
    expected_output="""
{
  "identified_risks": [
    {
      "risk": "...",
      "impact": "...",
      "source_reference": "Mention section or context if available"
    }
  ]
}
""",
    agent=risk_expert,
    context=[extraction_task],
    async_execution=False
)


# Task 4: Final compliance review and structured reporting
compliance_task = Task(
    description="""
Review the financial metrics and risk analysis.

Combine them into a final structured JSON response.

Rules:
- Ensure no fabricated data exists.
- Ensure all information comes from prior tasks.
- If data is incomplete, mention limitations.
- Include mandatory disclaimer.
- Do not provide financial advice or investment guarantees.

Return only valid JSON.
""",
    expected_output="""
{
  "summary": "High-level summary based strictly on document findings",
  "financial_metrics": {
    "revenue": "...",
    "expenses": "...",
    "net_income": "...",
    "growth_trends": "..."
  },
  "risk_analysis": [
    {
      "risk": "...",
      "impact": "..."
    }
  ],
  "limitations": "Describe any missing or unclear data in the document",
  "disclaimer": "This analysis is based only on the provided document and does not constitute financial advice."
}
""",
    agent=compliance,
    context=[analysis_task, risk_task],
    async_execution=False
)