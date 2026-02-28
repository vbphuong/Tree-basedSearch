# Pathfinding Visualizer

A full-stack application for visualizing various pathfinding algorithms. Built with Next.js (frontend) and FastAPI (backend), this project allows users to create custom graphs and watch different search algorithms find optimal paths in real-time.

## Project Overview

This project consists of two main components:

1. **PathSearch (Backend)** - FastAPI server implementing 7 search algorithms
2. **pathfinder-ui (Frontend)** - Next.js interactive graph visualization interface

## Architecture & Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    User Interaction Flow                         │
└─────────────────────────────────────────────────────────────────┘

Step 1: Create Graph (Frontend)
   │
   ├─ User clicks canvas to add nodes
   ├─ User creates edges with costs (directed/undirected)
   └─ Graph state stored in React hooks
   
Step 2: Select Origin & Destinations (Frontend)
   │
   ├─ User selects starting node (origin)
   ├─ User selects one or more destination nodes
   └─ Selection stored in graph state
   
Step 3: Choose Algorithm & Solve
   │
   ├─ User selects search algorithm (BFS, DFS, A*, etc.)
   ├─ Frontend sends POST request to /solve endpoint
   │
   ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Backend Processing                          │
└─────────────────────────────────────────────────────────────────┘
   │
   ├─ FastAPI receives graph data and algorithm choice
   ├─ Converts nodes/edges into PathFinder problem
   ├─ Executes selected search algorithm
   ├─ Returns solution path, cost, and expanded nodes
   │
   ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Frontend Visualization                        │
└─────────────────────────────────────────────────────────────────┘
   │
   ├─ Receives solution from backend
   ├─ Highlights solution path on graph canvas
   └─ Displays cost and performance metrics
```

## Features

### Search Algorithms Implemented

**Uninformed Search:**
- **BFS (Breadth-First Search)** - Explores level by level, optimal for unweighted graphs
- **DFS (Depth-First Search)** - Explores depth-first, memory efficient
- **Dijkstra's Algorithm** - Finds shortest path in weighted graphs
- **IDDFS (Iterative Deepening DFS)** - Memory-efficient depth-first exploration

**Informed Search:**
- **A* Search** - Uses heuristics for optimal pathfinding
- **GBFS (Greedy Best-First Search)** - Fast but not always optimal
- **IDA* (Iterative Deepening A*)** - Memory-efficient A*

### Key Features

- **Interactive Graph Builder**: Click-to-create nodes and edges
- **Flexible Edge Types**: Support for directed and undirected edges with custom costs
- **Multiple Destinations**: Find paths that visit multiple goal nodes
- **Real-time Visualization**: See solution paths highlighted immediately
- **Performance Metrics**: View path cost and nodes expanded

## Project Structure

```
Assignment2/
├── README.md                    # This file
├── PathSearch/                  # Backend (FastAPI)
│   ├── main.py                 # FastAPI application & API endpoints
│   ├── search.py               # Command-line interface
│   ├── requirements.txt        # Python dependencies
│   ├── core/                   # Search algorithm implementations
│   │   ├── search_uninformed.py
│   │   ├── search_informed.py
│   │   ├── problem.py
│   │   └── priority_queue.py
│   ├── problems/               # Problem-specific logic
│   │   ├── pathfinder.py      # PathFinder problem class
│   │   └── h_for_path.py      # Heuristic functions
│   ├── utils/                  # Utilities
│   │   ├── loaders.py         # Load test files
│   │   └── display.py         # Visualization
│   └── tests/                  # Test cases
│       └── test_*.txt
└── pathfinder-ui/              # Frontend (Next.js)
    ├── app/
    │   ├── page.tsx           # Main application page
    │   ├── layout.tsx         # Root layout
    │   └── globals.css        # Global styles
    ├── components/
    │   ├── GraphCanvas.tsx    # Interactive graph visualization
    │   └── EdgeForm.tsx       # Edge creation form
    ├── hooks/
    │   ├── useGraph.ts        # Graph state management
    │   └── useSearch.ts       # Backend API integration
    ├── services/
    │   └── solverApi.ts       # API client
    └── types/
        └── graph.ts           # TypeScript types
```

## Getting Started

### Prerequisites

- **Backend**: Python 3.8+
- **Frontend**: Node.js 20+

### Installation

#### 1. Backend Setup

```bash
cd PathSearch

# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn main:app --reload
```

The API will run at `http://localhost:8000`

#### 2. Frontend Setup

```bash
cd pathfinder-ui

# Install dependencies
npm install

# Start development server
npm run dev
```

The UI will be available at `http://localhost:3000`

## Usage

### Web Application (Recommended)

1. Open `http://localhost:3000`
2. **Step 1**: Click on canvas to create nodes, add edges with costs
3. **Step 2**: Select origin (click once) and destinations (click to toggle)
4. **Step 3**: Choose algorithm and click "Solve"
5. View the solution path highlighted on the graph

### Command-Line Interface

Run algorithms directly from the terminal:

```bash
cd PathSearch
python search.py tests/test_01_assignment_example.txt astar
```

**Available methods**: `bfs`, `dfs`, `dijk`, `astar`, `gbfs`, `ida`, `iddfs`

### API Endpoint

**POST** `http://localhost:8000/solve`

Request:
```json
{
  "nodes": {
    "1": [100, 100],
    "2": [200, 100],
    "3": [150, 200]
  },
  "edges": [
    {
      "from_node": 1,
      "to": 2,
      "cost": 10,
      "oneWay": false
    },
    {
      "from_node": 2,
      "to": 3,
      "cost": 15,
      "oneWay": false
    }
  ],
  "origin": 1,
  "destinations": [3],
  "method": "astar"
}
```

Response:
```json
{
  "path": [1, 2, 3],
  "cost": 25,
  "expanded": 3
}
```

## Data Flow Details

### Frontend to Backend Communication

1. **Graph Creation**: User builds graph in `GraphCanvas.tsx`
   - Nodes stored with coordinates: `{id: number, x: number, y: number}`
   - Edges stored with costs: `{from_node, to, cost, oneWay}`

2. **API Request**: `useSearch.ts` hook calls `solverApi.ts`
   ```typescript
   const result = await fetch('http://localhost:8000/solve', {
     method: 'POST',
     body: JSON.stringify({ nodes, edges, origin, destinations, method })
   })
   ```

3. **Backend Processing**: `main.py` receives request
   - Converts data to `PathFinder` problem instance
   - Executes selected algorithm from `core/` modules
   - Returns solution path and metrics

4. **Visualization**: Frontend receives response
   - Updates graph state with solution path
   - Highlights path on canvas
   - Displays cost and nodes expanded

## Testing

### Run All Tests

```bash
cd PathSearch
python run_tests.py
```

### Visualize Test Results

```bash
python visualize_tests.py
```

### Test File Format

```
# Origin and destinations (space-separated)
1 2 3

# Edges: from to cost
1 2 5
2 3 10

# Node coordinates: id x y
1 0 0
2 5 0
3 5 5
```

## API Documentation

Once the backend is running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Technologies Used

### Backend
- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation
- **CORS Middleware** - Cross-origin support

### Frontend
- **Next.js 16** - React framework
- **TypeScript** - Type-safe development
- **Tailwind CSS 4** - Utility-first styling
- **React 19** - UI library

## Development Tips

### Backend
- Algorithms are modular in `core/search_*.py`
- Add new algorithms by implementing in core and registering in `search_methods` dict
- Heuristic functions defined in `problems/h_for_path.py`

### Frontend
- Graph state managed in `useGraph.ts` hook
- Canvas rendering in `GraphCanvas.tsx`
- Update API URL in `services/solverApi.ts` for production

## Troubleshooting

**Frontend can't connect to backend:**
- Ensure backend is running on port 8000
- Check CORS settings in `main.py`
- Verify API URL in `services/solverApi.ts`

**No solution found:**
- Check if graph is connected
- Verify edges are properly defined
- Ensure destination nodes are reachable from origin

## License

COS30019 Assignment 2 - Swinburne University of Technology
# Search
