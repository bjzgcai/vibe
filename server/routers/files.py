from fastapi import APIRouter, HTTPException, Query
from models.schemas import FileRequest
from services import file_manager

router = APIRouter(prefix="/api/files", tags=["files"])

@router.get("/{file_path:path}")
async def read_file(file_path: str, projectId: str = Query(...)):
    """Read a file from a project"""
    try:
        content = file_manager.read_file(projectId, file_path)
        return {"content": content}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def write_file(request: FileRequest):
    """Write a file to a project"""
    try:
        file_manager.write_file(request.projectId, request.path, request.content)
        return {"message": "File written successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{file_path:path}")
async def delete_file(file_path: str, projectId: str = Query(...)):
    """Delete a file from a project"""
    try:
        file_manager.delete_file(projectId, file_path)
        return {"message": "File deleted successfully"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
