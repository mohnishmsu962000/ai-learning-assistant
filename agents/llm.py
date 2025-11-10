from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

llm_claude = ChatAnthropic(model="claude-sonnet-4-20250514", anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"))

llm_chatgpt = ChatOpenAI(model='gpt-4o', temperature=0, openai_api_key=os.getenv('OPENAI_API_KEY'))
