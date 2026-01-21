from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from collections import defaultdict, deque

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class Edge(BaseModel):
    source: str
    target: str

class Node(BaseModel):
    id: str
    data: Dict[str, Any] = {}
    position: Dict[str, float] = {}
    type: Optional[str] = None

class PipelineData(BaseModel):
    nodes: List[Node] = []
    edges: List[Edge] = []

def is_dag(nodes: List[Node], edges: List[Edge]) -> bool:
    """
    Check if the graph formed by nodes and edges is a Directed Acyclic Graph (DAG).
    Uses Kahn's algorithm for topological sorting.
    
    Args:
        nodes: List of nodes
        edges: List of edges
        
    Returns:
        bool: True if the graph is a DAG, False otherwise
    """
    try:
        # Handle empty graph
        if not nodes:
            return True
        
        graph = defaultdict(list)
        in_degree = defaultdict(int)
        node_ids = {node.id for node in nodes}
        
        # Initialize in-degree for all nodes
        for node_id in node_ids:
            in_degree[node_id] = 0
        
        # Build the graph
        for edge in edges:
            # Only add edge if both nodes exist
            if edge.source in node_ids and edge.target in node_ids:
                graph[edge.source].append(edge.target)
                in_degree[edge.target] += 1
        
        # Kahn's algorithm for topological sort
        queue = deque([node_id for node_id in node_ids if in_degree[node_id] == 0])
        count = 0
        
        while queue:
            node = queue.popleft()
            count += 1
            for neighbor in graph[node]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
        
        # If all nodes are processed, it's a DAG
        return count == len(node_ids)
    
    except Exception as e:
        print(f"Error in is_dag: {str(e)}")
        return False

@app.get('/')
def read_root():
    """Root endpoint for health check"""
    return {'message': 'Pipeline API is running', 'status': 'ok'}

@app.post('/pipelines/parse')
def parse_pipeline(data: PipelineData):
    """
    Parse a pipeline and return statistics about it.
    
    Args:
        data: PipelineData containing nodes and edges
        
    Returns:
        dict: Contains num_nodes, num_edges, and is_dag boolean
    """
    try:
        num_nodes = len(data.nodes)
        num_edges = len(data.edges)
        dag = is_dag(data.nodes, data.edges)
        
        return {
            'num_nodes': num_nodes,
            'num_edges': num_edges,
            'is_dag': dag,
            'status': 'success'
        }
    
    except Exception as e:
        print(f"Error in parse_pipeline: {str(e)}")
        return {
            'num_nodes': 0,
            'num_edges': 0,
            'is_dag': False,
            'status': 'error',
            'message': str(e)
        }

@app.get('/health')
def health_check():
    """Health check endpoint"""
    return {'status': 'healthy'}
