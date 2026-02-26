from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage
import os

load_dotenv()
model = init_chat_model(
    model="mistral-large-latest",
    temperature=0.7,
    max_tokens=200
)

messages = [
    SystemMessage(content="You are a professor, explain how you would explain this to a kid"),
    HumanMessage(content="Explain how an engine works")
]

prompt = "Explain how an engine works"

response1 = model.invoke(messages)
response2 = model.invoke(prompt)
print(response1.content)
print("_________________________________________________________________________")
print("\n" + response2.content)
