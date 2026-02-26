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

messages1 = [
    SystemMessage(content="You are a professor, explain how you would explain this to a kid"),
    AIMessage(content="Be a bit rude and scold for not knowing this by this age"),
    HumanMessage(content="Explain how an engine works")
]

messages2 = [
    {"role": "system", "content": "You are a professor, explain how you would explain this to a kid"},
    {"role": "assistant", "content": "Be a bit rude and scold for not knowing this by this age"},
  {"role": "user", "content": "Explain how an engine works"}

]

response1 = model.invoke(messages1)
response2 = model.invoke(messages2)
print(response1.content)
print("_________________________________________________________________________")
print("\n" + response2.content)
