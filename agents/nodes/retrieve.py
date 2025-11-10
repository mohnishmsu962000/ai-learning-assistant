from agents.state import LearnState

def retrieve_node(state: LearnState) -> dict:
    
    chunks = ["some text", "another text"]
    
    return {
        'chunks' : chunks
    }