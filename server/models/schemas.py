from pydantic import BaseModel
from typing import List, Optional, Literal

class FileNode(BaseModel):
    name: str
    path: str
    type: Literal['file', 'folder']
    children: Optional[List['FileNode']] = None
    content: Optional[str] = None

class Project(BaseModel):
    id: str
    name: str
    files: List[FileNode]
    createdAt: str

class CreateProjectRequest(BaseModel):
    name: str
    template: Optional[Literal['react', 'nextjs', 'html', 'blank']] = 'blank'

class FileRequest(BaseModel):
    path: str
    content: str
    projectId: str

class PreviewRequest(BaseModel):
    projectId: str

class PreviewResponse(BaseModel):
    url: str

class ChatRequest(BaseModel):
    message: str
    context: Optional[str] = None

class ChatResponse(BaseModel):
    response: str

class GenerateCodeRequest(BaseModel):
    prompt: str

class GenerateCodeResponse(BaseModel):
    code: str

class ExplainCodeRequest(BaseModel):
    code: str

class ExplainCodeResponse(BaseModel):
    explanation: str
