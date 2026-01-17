# Testing Guide for Vibe Coding

This document provides comprehensive testing steps for the Vibe Coding platform.

## Prerequisites

- Both backend and frontend servers are running:
  - Backend: `http://localhost:8000`
  - Frontend: `http://localhost:3000`

## Manual Testing Steps

### 1. Backend API Testing

#### Health Check
```bash
curl http://localhost:8000/health
# Expected: {"status":"healthy"}
```

#### Create a Project
```bash
curl -X POST http://localhost:8000/api/projects/ \
  -H "Content-Type: application/json" \
  -d '{"name":"My Test Project","template":"blank"}'
```
Expected: JSON response with project ID and default files

#### List Projects
```bash
curl http://localhost:8000/api/projects/
```
Expected: Array of all projects

#### Get Project Details
```bash
curl http://localhost:8000/api/projects/{project-id}
```
Replace `{project-id}` with actual ID from previous step

#### Read a File
```bash
curl "http://localhost:8000/api/files/index.html?projectId={project-id}"
```
Expected: File content in JSON format

#### Write a File
```bash
curl -X POST http://localhost:8000/api/files/ \
  -H "Content-Type: application/json" \
  -d '{
    "projectId": "{project-id}",
    "path": "index.html",
    "content": "<!DOCTYPE html><html><body><h1>Updated!</h1></body></html>"
  }'
```

#### AI Chat Test
```bash
curl -X POST http://localhost:8000/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Explain what a React component is",
    "context": null
  }'
```
Expected: AI response explaining React components

### 2. Frontend Testing

#### Home Page
1. Open `http://localhost:3000`
2. Verify:
   - ✓ Page loads without errors
   - ✓ "Vibe Coding" header is visible
   - ✓ Three feature cards are displayed
   - ✓ "开始编程" (Start Coding) button is clickable

#### Navigate to Editor
1. Click "开始编程" button
2. Verify:
   - ✓ Redirects to `/editor`
   - ✓ Editor layout loads
   - ✓ Navbar with "新建项目" button is visible

#### Create a New Project
1. Click "新建项目" (New Project) button
2. Enter project name: "Test Project"
3. Click "创建" (Create)
4. Verify:
   - ✓ Modal closes
   - ✓ Project appears in file explorer
   - ✓ Default files are visible (index.html, style.css, script.js)

#### File Navigation
1. Click on "index.html" in file explorer
2. Verify:
   - ✓ File opens in editor
   - ✓ Tab appears at top of editor
   - ✓ File content is displayed
   - ✓ Syntax highlighting is active
3. Click on "style.css"
4. Verify:
   - ✓ New tab opens
   - ✓ CSS content is displayed with proper highlighting

#### Code Editing
1. Edit "index.html" content
2. Change `<h1>Hello, World!</h1>` to `<h1>Testing Vibe Coding!</h1>`
3. Verify:
   - ✓ Changes are reflected in editor
   - ✓ Preview panel updates automatically
   - ✓ No console errors

#### Preview Panel
1. View the preview panel on the right
2. Verify:
   - ✓ Preview shows "Testing Vibe Coding!" heading
   - ✓ Styles from style.css are applied
   - ✓ Preview refreshes when code changes

#### File Tabs
1. Open multiple files
2. Click between tabs
3. Close tabs using X button
4. Verify:
   - ✓ Can switch between open files
   - ✓ Tabs can be closed
   - ✓ Active file is highlighted

#### Terminal/Console (Optional)
1. Look for terminal toggle in the UI
2. If available, verify:
   - ✓ Can open/close terminal
   - ✓ Console output is displayed

#### AI Assistant (If API Key is Configured)
1. Look for AI assistant button (sparkles icon)
2. Click to open AI assistant panel
3. Type a question: "How do I center a div in CSS?"
4. Verify:
   - ✓ Message is sent
   - ✓ Loading indicator appears
   - ✓ AI response is displayed
   - ✓ Response is relevant to question

**Note**: AI features require a valid `OPEN_ROUTER_API_KEY` in `/server/.env.local`

### 3. Integration Testing

#### Full Workflow Test
1. Create a new project
2. Modify all three files (HTML, CSS, JS)
3. Verify preview updates correctly
4. Save the project (if save feature implemented)
5. Reload the page
6. Verify project persists (if persistence implemented)

### 4. Error Handling

#### Network Error Simulation
1. Stop the backend server
2. Try creating a new project
3. Verify:
   - ✓ Error is handled gracefully
   - ✓ User sees appropriate error message

#### Invalid Input
1. Try creating a project with empty name
2. Verify:
   - ✓ Validation prevents creation
   - ✓ User feedback is provided

### 5. Browser Console Check

Open browser developer tools (F12) and check:
- ✓ No JavaScript errors
- ✓ No failed network requests (when backend is running)
- ✓ React components render without warnings

### 6. Responsive Design (Optional)

1. Resize browser window
2. Test on different screen sizes
3. Verify:
   - ✓ Layout adapts appropriately
   - ✓ All features remain accessible

## Automated Testing

### Backend Tests
```bash
cd server
pytest
```

### Frontend Tests
```bash
cd webapp
pnpm test
```

## Chrome DevTools Testing

If Chrome DevTools MCP is available:

1. Start Chrome with remote debugging enabled
2. Connect Chrome DevTools MCP
3. Navigate to `http://localhost:3000`
4. Take snapshots and screenshots
5. Monitor network requests
6. Check console output
7. Verify performance metrics

## Known Issues

- [ ] Chrome DevTools MCP connection may require Chrome restart
- [ ] AI features require valid API key configuration
- [ ] File persistence uses local file system (not database)

## Test Results Summary

### Backend ✓
- [x] Health check endpoint working
- [x] Project creation working
- [x] File operations working
- [x] API responses correct
- [x] CORS configured properly

### Frontend
- [ ] Home page renders (verify manually)
- [ ] Editor page loads (verify manually)
- [ ] Project creation works (verify manually)
- [ ] File editing works (verify manually)
- [ ] Preview updates (verify manually)
- [ ] AI assistant responds (verify manually with API key)

## Next Steps

1. Open browser and test: `http://localhost:3000`
2. Follow the manual testing steps above
3. Report any issues found
4. Test AI features after configuring API key
5. Consider adding automated tests

## Troubleshooting

### Backend not starting
- Check if port 8000 is available
- Verify Python dependencies are installed
- Check `.env.local` file exists

### Frontend not starting
- Check if port 3000 is available
- Run `pnpm install` to ensure dependencies
- Clear `.next` directory and restart

### API errors
- Verify backend is running
- Check CORS configuration
- Verify API URL in frontend `.env.local`

### AI features not working
- Verify `OPEN_ROUTER_API_KEY` is set
- Check API key is valid
- Review backend logs for errors
