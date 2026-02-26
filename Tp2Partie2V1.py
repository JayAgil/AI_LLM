from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
import os

load_dotenv()
model = init_chat_model(
    model="mistral-large-latest",
    temperature=0.7,
    max_tokens=200
)

role = "professor"
concept = "how an engine works"

messages1 = [
    SystemMessage(content=f"You are a {role}, explain how you would explain this to a kid"),
    HumanMessage(content=f"Explain {concept}")
]

messages2 = [
  {"role": "system", "content": f"You are a {role}, explain how you would explain this to a kid"},
  {"role": "user", "content": f"Explain {concept}"}
]

response1 = model.invoke(messages1)
response2 = model.invoke(messages2)
print(response1.content)
print("_________________________________________________________________________")
print("\n" + response2.content)
