import os
import json
from services.project_manager import PROJECTS_DIR, get_project

def read_file(project_id: str, file_path: str) -> str:
    """Read a file from a project"""
    project_dir = os.path.join(PROJECTS_DIR, project_id)
    full_path = os.path.join(project_dir, file_path)

    if not os.path.exists(full_path):
        raise ValueError(f'File {file_path} not found')

    with open(full_path, 'r') as f:
        return f.read()

def write_file(project_id: str, file_path: str, content: str) -> None:
    """Write a file to a project"""
    project_dir = os.path.join(PROJECTS_DIR, project_id)
    full_path = os.path.join(project_dir, file_path)

    # Ensure directory exists
    os.makedirs(os.path.dirname(full_path), exist_ok=True)

    with open(full_path, 'w') as f:
        f.write(content)

    # Update project metadata
    project = get_project(project_id)

    # Find and update file in project files list
    def update_file_content(files, path, content):
        for file in files:
            if file.path == path:
                file.content = content
                return True
            if file.type == 'folder' and file.children:
                if update_file_content(file.children, path, content):
                    return True
        return False

    # If file doesn't exist in project, add it
    if not update_file_content(project.files, file_path, content):
        from models.schemas import FileNode
        file_name = os.path.basename(file_path)
        new_file = FileNode(
            name=file_name,
            path=file_path,
            type='file',
            content=content
        )
        project.files.append(new_file)

    # Save updated project metadata
    project_file = os.path.join(project_dir, 'project.json')
    with open(project_file, 'w') as f:
        json.dump(project.model_dump(), f, indent=2)

def delete_file(project_id: str, file_path: str) -> None:
    """Delete a file from a project"""
    project_dir = os.path.join(PROJECTS_DIR, project_id)
    full_path = os.path.join(project_dir, file_path)

    if os.path.exists(full_path):
        os.remove(full_path)

    # Update project metadata
    project = get_project(project_id)

    def remove_file(files, path):
        for i, file in enumerate(files):
            if file.path == path:
                files.pop(i)
                return True
            if file.type == 'folder' and file.children:
                if remove_file(file.children, path):
                    return True
        return False

    remove_file(project.files, file_path)

    # Save updated project metadata
    project_file = os.path.join(project_dir, 'project.json')
    with open(project_file, 'w') as f:
        json.dump(project.model_dump(), f, indent=2)
