from agents.llm import llm_chatgpt, llm_claude
from agents.state import LearnState
from typing import TypedDict
from agents.prompts import generate_decision_prompt

class DecisionState(TypedDict):
    whether_rag: bool

llm_wso = llm_chatgpt.with_structured_output(DecisionState)


def decide_node(state: LearnState) -> dict:
    
    query = state.query.strip()
    prompt = generate_decision_prompt(query)
    
    rag_decision = llm_wso.invoke(prompt)
    
    return {
        'whether_rag': rag_decision.get('whether_rag', False)
    }
