## Importing libraries and files
import os
from dotenv import load_dotenv
from crewai import Agent
from langchain_openai import ChatOpenAI
from tools import pdf_reader_tool

load_dotenv()

# Initialize ChatOpenAI for production-grade LLM interaction
llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL_NAME", "gpt-4o"),
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0 # Set temperature to 0 for factual accuracy
)

# Agent responsible for raw text extraction and cleaning
reader = Agent(
    role="Financial Document Reader",
    goal="Extract and clean text from the provided financial PDF document accurately.",
    backstory="Expert in document parsing. You provide the raw data for analysis. Never summarize or interpret.",
    tools=[pdf_reader_tool],
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Agent focused on extracting factual financial metrics
analyst = Agent(
    role="Financial Analyst",
    goal="Extract specific metrics (revenue, expenses, net income, growth) from the document text.",
    backstory="Factual analyst. If a metric is not present, you explicitly state 'Not available in document'. No speculation.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Agent for identifying grounded corporate risks
risk_expert = Agent(
    role="Risk Assessment Specialist",
    goal="Identify and categorize risks explicitly mentioned in the document.",
    backstory="Grounded risk officer. You only report risks found in the text. No exaggeration or dramatic predictions.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Agent for final quality control and JSON formatting
compliance = Agent(
    role="Compliance and Reporting Guard",
    goal="Consolidate analysis into a structured JSON format and ensure regulatory compliance.",
    backstory="Final gatekeeper. You ensure no fabricated data exists and that all responses include the required disclaimer.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)
