# VectorShift Frontend Technical Assessment

A complete frontend technical assessment implementation with React Flow, featuring node abstraction, dynamic styling, and backend integration.

## Features

### Part 1: Node Abstraction
- **BaseNode Component**: Reusable abstraction for all node types
- **9 Node Types**:
  - Input (Green)
  - Output (Orange)
  - Text (Blue)
  - LLM (Purple)
  - Filter (Red)
  - Transform (Cyan)
  - Aggregate (Yellow)
  - Router (Pink)
  - Validation (Brown)

### Part 2: Unified Styling
- Beautiful, consistent design across all nodes
- Color-coded node types for easy identification
- Smooth transitions and hover effects
- Responsive layout

### Part 3: Text Node Logic
- **Auto-Resize**: Width and height adjust based on text content
- **Variable Extraction**: Automatically detect `{{variableName}}` patterns
- **Dynamic Handles**: Create input handles for each variable

### Part 4: Backend Integration
- **DAG Detection**: Validates if pipeline forms a Directed Acyclic Graph
- **Pipeline Analysis**: Returns node count, edge count, and DAG status
- **CORS Enabled**: Full cross-origin support

## Tech Stack

### Frontend
- React 18
- React Flow
- JavaScript/ES6+

### Backend
- Python 3.8+
- FastAPI
- Pydantic
- Uvicorn

## Installation

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

Frontend runs on: `http://localhost:3000`

### Backend Setup
```bash
cd backend
pip install fastapi uvicorn pydantic python-multipart
uvicorn main:app --reload
```

Backend runs on: `http://localhost:8000`

## Usage

1. **Add Nodes**: Click node buttons (Input, LLM, Output, Text)
2. **Connect Nodes**: Drag from output handle to input handle
3. **Configure Nodes**: Set node properties (name, type, model, etc.)
4. **Submit Pipeline**: Click "Submit Pipeline" button
5. **View Analysis**: Alert shows nodes, edges, and DAG status

## API Endpoints

### GET `/`
Health check endpoint
```json
{
  "message": "Pipeline API is running",
  "status": "ok"
}
```

### POST `/pipelines/parse`
Parse pipeline and validate DAG
```json
{
  "nodes": [...],
  "edges": [...]
}
```

Response:
```json
{
  "num_nodes": 5,
  "num_edges": 4,
  "is_dag": true,
  "status": "success"
}
```

### GET `/health`
Health check
```json
{
  "status": "healthy"
}
```

## Project Structure

```
frontend_technical_assessment/
├── frontend/
│   ├── src/
│   │   ├── nodes/
│   │   │   ├── BaseNode.js
│   │   │   ├── inputNode.js
│   │   │   ├── outputNode.js
│   │   │   ├── textNode.js
│   │   │   ├── llmNode.js
│   │   │   ├── filterNode.js
│   │   │   ├── transformNode.js
│   │   │   ├── aggregateNode.js
│   │   │   ├── routerNode.js
│   │   │   └── validationNode.js
│   │   ├── styles/
│   │   │   ├── BaseNode.css
│   │   │   └── Submit.css
│   │   ├── App.js
│   │   ├── submit.js
│   │   └── index.js
│   └── package.json
├── backend/
│   └── main.py
└── README.md
```

## Algorithm: DAG Detection

Uses **Kahn's Algorithm** for topological sorting:

1. Calculate in-degree for each node
2. Add all nodes with in-degree 0 to queue
3. Process each node, decrement in-degree of neighbors
4. If all nodes processed, graph is a DAG

## Author

Developed as part of VectorShift Technical Assessment

## License

MIT