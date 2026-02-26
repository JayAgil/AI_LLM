import time
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

PROMPT = "Explain what artificial intelligence is in simple terms."


def test_model(model, name):
    print("")
    print(f"Testing: {name}")
    print("")
    start = time.time()
    response = model.invoke(PROMPT)
    end = time.time()
    print("")
    print("Response:")
    print(response.content)
    print(f"Time taken: {round(end - start, 2)} seconds")
    print("--------------------------------------------")


