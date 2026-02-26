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
prompt1 = "Classifie le sentiment : positif, négatif ou neutre, Phrase: Il fait super beau aujourd’hui. Réponse:"
prompt2 = """
Classifie le sentiment : positif, négatif ou neutre.

Phrase: J'adore ce film.
Réponse: positif

Phrase: Je déteste ce service.
Réponse: négatif

Phrase: Il fait super beau aujourd’hui.
Réponse:
"""

response1 = model.invoke(prompt1)
response2 = model.invoke(prompt1)

print(response1.content)
print(response2.content)
