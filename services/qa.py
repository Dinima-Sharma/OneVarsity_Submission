from fastapi import APIRouter, UploadFile
from pydantic import BaseModel
from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
import pdfplumber
from docx import Document

router = APIRouter()

class QARequest(BaseModel):
    context: str
    question: str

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

prompt_template = PromptTemplate(
    input_variables=["context", "question"],
    template="You are a helpful assistant. Use the context below to answer the question.\n\nContext: {context}\n\nQuestion: {question}\n\nAnswer:"
)

@router.post("/qa")
async def question_answer(request: QARequest):
    prompt = prompt_template.format(context=request.context, question=request.question)
    answer = llm.invoke(prompt)
    return {"answer": answer}

@router.post("/qa/file")
async def question_answer_file(file: UploadFile, question: str):
    context = extract_text(file)
    prompt = prompt_template.format(context=context, question=question)
    answer = llm.invoke(prompt)
    return {"answer": answer}
