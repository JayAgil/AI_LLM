from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field


model = ChatOllama(
    model="qwen2:7b",
    temperature=0.7,
    max_tokens=200
)

response = model.invoke("What is car ?")
print(response.content)
