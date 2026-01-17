# Vibe Coding System Architecture

## Overview
A web-based coding platform inspired by Coze Web Coding (网页编程), built with React 19, Next.js 16, and FastAPI with Claude Agent SDK integration.

## Frontend Architecture (Next.js 16 + React 19 + TypeScript)

### Main Components

1. **Layout Structure**
   ```
   ┌─────────────────────────────────────────────────┐
   │  Top Navigation Bar (Logo, Project, New, etc)   │
   ├──────────┬──────────────────────┬───────────────┤
   │          │                      │               │
   │  File    │   Code Editor        │   Preview     │
   │  Tree    │   (Monaco Editor)    │   Panel       │
   │          │                      │               │
   │          │                      │               │
   ├──────────┴──────────────────────┴───────────────┤
   │  Terminal / Console Output                      │
   └─────────────────────────────────────────────────┘
   ```

2. **Core Components**
   - `Navbar`: Top navigation with project management
   - `FileExplorer`: Left sidebar with file tree
   - `CodeEditor`: Monaco-based code editor
   - `PreviewPanel`: Live preview for web applications
   - `Terminal`: Console output and errors
   - `AIAssistant`: Chat interface with Claude

3. **Tech Stack**
   - Next.js 16 (App Router)
   - React 19 with TypeScript
   - TailwindCSS for styling
   - Monaco Editor for code editing
   - Zustand/Context for state management

### Key Features

1. **Project Management**
   - Create new projects (React, Next.js, HTML/CSS/JS templates)
   - Open existing projects
   - Delete projects
   - Project file structure visualization

2. **Code Editor**
   - Syntax highlighting for multiple languages
   - Auto-completion
   - Multi-file editing with tabs
   - Code formatting

3. **Live Preview**
   - Real-time preview of web applications
   - Iframe-based sandboxing
   - Auto-refresh on file changes

4. **AI Assistant** (Powered by Claude Agent SDK)
   - Code generation
   - Code explanation
   - Bug fixing
   - Refactoring suggestions

## Backend Architecture (FastAPI + Claude Agent SDK)

### API Endpoints

```
POST   /api/projects              # Create new project
GET    /api/projects              # List all projects
GET    /api/projects/{id}         # Get project details
DELETE /api/projects/{id}         # Delete project

GET    /api/projects/{id}/files   # List project files
GET    /api/files/{path}          # Read file content
POST   /api/files                 # Create/update file
DELETE /api/files/{path}          # Delete file

POST   /api/preview               # Generate preview
POST   /api/execute               # Execute code

POST   /api/ai/chat               # AI assistant chat
POST   /api/ai/generate           # Generate code
POST   /api/ai/explain            # Explain code
```

### Tech Stack
- FastAPI for REST API
- Claude Agent SDK (Python) for AI features
- File system management for project storage
- WebSocket support for real-time updates (optional)

### Claude Agent SDK Integration

1. **Agent Setup**
   - Initialize Claude Agent with OpenRouter API key
   - Configure agent for coding assistance tasks
   - Implement context management for multi-turn conversations

2. **Capabilities**
   - Code generation from natural language
   - Code review and suggestions
   - Debugging assistance
   - Documentation generation

## Data Flow

```
User Action (Frontend)
    ↓
Next.js API Route / Direct API Call
    ↓
FastAPI Backend
    ↓
Claude Agent SDK (for AI features) / File System (for CRUD)
    ↓
Response to Frontend
    ↓
UI Update
```

## File Structure

### Frontend (`/webapp`)
```
webapp/
├── app/
│   ├── layout.tsx              # Root layout
│   ├── page.tsx                # Home/dashboard
│   ├── editor/
│   │   └── page.tsx            # Main editor view
│   └── api/                    # Next.js API routes (proxy to FastAPI)
├── components/
│   ├── navbar/
│   ├── file-explorer/
│   ├── code-editor/
│   ├── preview-panel/
│   ├── terminal/
│   └── ai-assistant/
├── lib/
│   ├── api.ts                  # API client
│   └── store.ts                # State management
└── public/
```

### Backend (`/server`)
```
server/
├── main.py                     # FastAPI app entry
├── routers/
│   ├── projects.py
│   ├── files.py
│   └── ai.py
├── services/
│   ├── claude_agent.py         # Claude Agent SDK integration
│   ├── project_manager.py
│   └── file_manager.py
├── models/
│   └── schemas.py              # Pydantic models
└── .env.local                  # API keys
```

## Design System (Coze-inspired)

### Color Scheme
- Background: `#1a1a1a` (dark mode primary)
- Secondary bg: `#0f0f0f` (header/footer)
- Border: `#2a2a2a`
- Text primary: `#ffffff`
- Text secondary: `#a0a0a0`
- Accent: `#3b82f6` (blue)

### Typography
- Font: System font stack or Inter
- Sizes: Consistent heading hierarchy

### Layout
- Minimal, clean interface
- Resizable panels
- Dark theme by default
- Smooth transitions

## Development Phases

### Phase 1: Frontend Setup
1. Create component structure
2. Implement file explorer
3. Integrate Monaco Editor
4. Build preview panel
5. Create basic UI

### Phase 2: Backend Setup
1. Initialize FastAPI project
2. Implement project/file CRUD
3. Set up Claude Agent SDK
4. Create API endpoints
5. Test integration

### Phase 3: Integration
1. Connect frontend to backend
2. Implement real-time preview
3. Add AI assistant features
4. Testing and debugging

### Phase 4: Testing & Refinement
1. Test with Chrome DevTools MCP
2. Fix bugs
3. Refine UI to match Coze
4. Performance optimization
