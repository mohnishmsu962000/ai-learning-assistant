from agents.llm import llm_chatgpt, llm_claude
from agents.state import LearnState
from typing import TypedDict
from agents.prompts import generate_answer_prompt, generate_system_prompt
from langchain_core.messages import SystemMessage

def generate_node(state: LearnState) -> dict:
    
    query = state.query
    chunks = state.chunks
    system_prompt = SystemMessage(generate_system_prompt())
    prompt = generate_answer_prompt(query, chunks)
    
    messages = [system_prompt, prompt]
    
    result = llm_claude.invoke(messages)
    answer = result.content.strip()
    
    return {
        'answer': answer
    }