from pydantic import BaseModel

class LearnState(BaseModel):
    query: str
    whether_rag: bool = False
    chunks: list = []
    answer: str