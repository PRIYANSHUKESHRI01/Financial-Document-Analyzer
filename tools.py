import os
from dotenv import load_dotenv
from crewai_tools import SerperDevTool
from langchain_community.document_loaders import PyPDFLoader
from crewai.tools import tool

load_dotenv()

# Serper search tool initialization
search_tool = SerperDevTool()

@tool("pdf_reader_tool")
def pdf_reader_tool(path: str) -> str:
    """Extracts and cleans text from a PDF file located at the specified path."""
    if not os.path.exists(path):
        return f"Error: File not found at path {path}"
    
    try:
        # Load PDF pages using PyPDFLoader
        loader = PyPDFLoader(path)
        pages = loader.load()
        
        # Extract and clean text from each page
        text_content = []
        for page in pages:
            # Basic cleaning: replace multiple newlines with single
            clean_page = " ".join(page.page_content.split())
            text_content.append(clean_page)
            
        return "\n\n".join(text_content)
    except Exception as e:
        return f"Error processing PDF: {str(e)}"

class InvestmentTool:
    @staticmethod
    def analyze_investment(data: str):
        return "Analysis based on document data"

class RiskTool:
    @staticmethod
    def create_assessment(data: str):
        return "Risk assessment based on document data"