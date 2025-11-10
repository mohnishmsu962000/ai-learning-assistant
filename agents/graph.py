from agents.nodes.decide import decide_node
from agents.nodes.generate import generate_node
from agents.nodes.retrieve import retrieve_node
from langgraph.graph import StateGraph, END
from agents.state import LearnState

def create_learning_assistant_graph():
    
    workflow = StateGraph(LearnState)
    
    workflow.add_node('decide', decide_node)
    workflow.add_node('generate', generate_node)
    workflow.add_node('retrieve', retrieve_node)
    
    def condition(state: LearnState):
        
        if state.whether_rag:
            return 'rag'
        else:
            return 'no-rag'
        
    
    workflow.set_entry_point('decide')
    workflow.add_conditional_edges('decide', condition, {
        'rag': 'retrieve',
        'no-rag': 'generate'
    })
    workflow.add_edge('retrieve', 'generate')
    
    return workflow.compile()