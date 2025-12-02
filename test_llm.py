from langchain_ollama import ChatOllama
import os

llm = ChatOllama(
    model="llama3.2:1b",
    base_url="http://localhost:11434"
)

from langchain_core.tools import tool

@tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

try:
    print("Invoking LLM with tools...")
    llm_with_tools = llm.bind_tools([add])
    response = llm_with_tools.invoke("What is 1 + 1?")
    print("Response received:")
    print(response.content)
    print("Tool calls:", response.tool_calls)
except Exception as e:
    print(f"Error: {e}")
