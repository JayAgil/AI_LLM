from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import os

load_dotenv()
model = init_chat_model(
    model="mistral-large-latest",
    temperature=0.7,
    max_tokens=200
)

response = model.invoke("What is car ?")
print(response.content)
