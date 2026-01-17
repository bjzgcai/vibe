from fastapi import APIRouter, HTTPException
from models.schemas import (
    ChatRequest, ChatResponse,
    GenerateCodeRequest, GenerateCodeResponse,
    ExplainCodeRequest, ExplainCodeResponse
)
from services import claude_agent

router = APIRouter(prefix="/api/ai", tags=["ai"])

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Chat with AI assistant"""
    try:
        response = await claude_agent.chat_with_ai(request.message, request.context)
        return ChatResponse(response=response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate", response_model=GenerateCodeResponse)
async def generate_code(request: GenerateCodeRequest):
    """Generate code based on a prompt"""
    try:
        code = await claude_agent.generate_code(request.prompt)
        return GenerateCodeResponse(code=code)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/explain", response_model=ExplainCodeResponse)
async def explain_code(request: ExplainCodeRequest):
    """Explain what a piece of code does"""
    try:
        explanation = await claude_agent.explain_code(request.code)
        return ExplainCodeResponse(explanation=explanation)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
