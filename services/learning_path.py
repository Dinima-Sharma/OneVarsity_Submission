from fastapi import APIRouter
from pydantic import BaseModel
from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate

router = APIRouter()

class LearningPathRequest(BaseModel):
    goal: str

llm = Ollama(model="mistral")

prompt_template = PromptTemplate(
    input_variables=["goal"],
    template="Suggest a personalized learning path with milestones for achieving the goal: {goal}. Keep it clear and structured in bullet points."
)

@router.post("/learning-path")
async def learning_path(request: LearningPathRequest):
    path = llm.invoke(prompt_template.format(goal=request.goal))
    return {"learning_path": path}
