from langchain_core.prompts import ChatPromptTemplate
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

prompt = ChatPromptTemplate.from_messages([
    ("system", "Tu es expert en {domaine}, niveau {niveau}, style {style}."),
    ("human", "Explique {concept}.")
])

messages = prompt.format_messages(
    domaine="physique",
    niveau="collège",
    style="humoristique",
    concept="trou noir"
)

response = model.invoke(messages)
print(response.content)
