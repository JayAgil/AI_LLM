from dotenv import load_dotenv
import os

load_dotenv()

print("Mistral Key:", os.getenv("MISTRAL_API_KEY"))
