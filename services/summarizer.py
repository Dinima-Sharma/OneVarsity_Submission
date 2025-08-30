from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
import pdfplumber
from docx import Document

router = APIRouter()

# Input model
class SummarizeRequest(BaseModel):
    text: str
    style: str = "short"  # "short" or "detailed"

# Initialize Ollama LLM
llm = Ollama(model="mistral")  

def extract_text(file: UploadFile):
    if file.content_type == "application/pdf":
        with pdfplumber.open(file.file) as pdf:
            return "\n".join(page.extract_text() for page in pdf.pages)
    elif file.content_type == "text/plain":
        return file.file.read().decode("utf-8")
    elif "wordprocessingml.document" in file.content_type:
        doc = Document(file.file)
        return "\n".join([p.text for p in doc.paragraphs])
    else:
        return ""

@router.post("/summarize")
async def summarize(request: SummarizeRequest):
    prompt_text = (
        f"Summarize the following text in 3 sentences (short) or 5-6 sentences (detailed) based on style '{request.style}':\n\n{request.text}"
        if request.style == "detailed"
        else f"Summarize the following text aggressively in 3 sentences:\n\n{request.text}"
    )
    prompt_template = PromptTemplate(input_variables=["content"], template=prompt_text)
    summary = llm.invoke(prompt_template.format(content=request.text))
    return {"summary": summary}

@router.post("/summarize/file")
async def summarize_file(file: UploadFile, style: str = "short"):
    text = extract_text(file)
    prompt_text = (
        f"Summarize the following text in 5-6 sentences (detailed):\n\n{text}"
        if style == "detailed"
        else f"Summarize the following text aggressively in 3 sentences:\n\n{text}"
    )
    prompt_template = PromptTemplate(input_variables=["content"], template=prompt_text)
    summary = llm.invoke(prompt_template.format(content=text))
    return {"summary": summary}
