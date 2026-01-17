import os
import json
import uuid
from datetime import datetime
from typing import List, Dict
from models.schemas import Project, FileNode, CreateProjectRequest

# In-memory storage (for simplicity - could be replaced with a database)
PROJECTS: Dict[str, Project] = {}
PROJECTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'projects')

# Ensure projects directory exists
os.makedirs(PROJECTS_DIR, exist_ok=True)

def get_project_templates(template: str) -> List[FileNode]:
    """Get project template files"""
    templates = {
        'blank': [
            FileNode(
                name='index.html',
                path='index.html',
                type='file',
                content='''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>New Project</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <h1>Hello, World!</h1>
    <script src="script.js"></script>
</body>
</html>'''
            ),
            FileNode(
                name='style.css',
                path='style.css',
                type='file',
                content='''body {
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 20px;
    background-color: #f0f0f0;
}

h1 {
    color: #333;
}'''
            ),
            FileNode(
                name='script.js',
                path='script.js',
                type='file',
                content='''console.log('Hello, World!');

// Your JavaScript code here'''
            ),
        ],
        'react': [
            FileNode(
                name='index.html',
                path='index.html',
                type='file',
                content='''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>React App</title>
</head>
<body>
    <div id="root"></div>
    <script crossorigin src="https://unpkg.com/react@18/umd/react.development.js"></script>
    <script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.development.js"></script>
    <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
    <script type="text/babel" src="app.jsx"></script>
</body>
</html>'''
            ),
            FileNode(
                name='app.jsx',
                path='app.jsx',
                type='file',
                content='''function App() {
    return (
        <div>
            <h1>Hello React!</h1>
            <p>Start building your app here.</p>
        </div>
    );
}

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);'''
            ),
        ],
        'html': [
            FileNode(
                name='index.html',
                path='index.html',
                type='file',
                content='''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Website</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }
    </style>
</head>
<body>
    <h1>Welcome to My Website</h1>
    <p>This is a simple HTML page.</p>
</body>
</html>'''
            ),
        ],
    }

    return templates.get(template, templates['blank'])

def create_project(request: CreateProjectRequest) -> Project:
    """Create a new project"""
    project_id = str(uuid.uuid4())
    files = get_project_templates(request.template)

    project = Project(
        id=project_id,
        name=request.name,
        files=files,
        createdAt=datetime.utcnow().isoformat()
    )

    PROJECTS[project_id] = project

    # Save to file system
    project_dir = os.path.join(PROJECTS_DIR, project_id)
    os.makedirs(project_dir, exist_ok=True)

    # Save project metadata
    with open(os.path.join(project_dir, 'project.json'), 'w') as f:
        json.dump(project.model_dump(), f, indent=2)

    # Save project files
    for file in files:
        if file.type == 'file':
            file_path = os.path.join(project_dir, file.path)
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            with open(file_path, 'w') as f:
                f.write(file.content or '')

    return project

def get_project(project_id: str) -> Project:
    """Get a project by ID"""
    if project_id in PROJECTS:
        return PROJECTS[project_id]

    # Try to load from file system
    project_dir = os.path.join(PROJECTS_DIR, project_id)
    project_file = os.path.join(project_dir, 'project.json')

    if os.path.exists(project_file):
        with open(project_file, 'r') as f:
            data = json.load(f)
            project = Project(**data)
            PROJECTS[project_id] = project
            return project

    raise ValueError(f'Project {project_id} not found')

def list_projects() -> List[Project]:
    """List all projects"""
    # Load all projects from file system
    if os.path.exists(PROJECTS_DIR):
        for project_id in os.listdir(PROJECTS_DIR):
            if project_id not in PROJECTS:
                try:
                    get_project(project_id)
                except:
                    pass

    return list(PROJECTS.values())

def delete_project(project_id: str) -> None:
    """Delete a project"""
    if project_id in PROJECTS:
        del PROJECTS[project_id]

    # Delete from file system
    project_dir = os.path.join(PROJECTS_DIR, project_id)
    if os.path.exists(project_dir):
        import shutil
        shutil.rmtree(project_dir)
