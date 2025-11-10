from fastapi import FastAPI
from pydantic import BaseModel
from agents.state import LearnState
from agents.graph import create_learning_assistant_graph


app = FastAPI()
graph = create_learning_assistant_graph()

class UserRequest(BaseModel):
    query: str

@app.post('/run-agent')
def run_learning_agent(request: UserRequest):
    
    state = LearnState(
        query = request.query,
        whether_rag = False,
        chunks = [],
        answer = ''
    )
    
    result = graph.invoke(state)
    
    return result


