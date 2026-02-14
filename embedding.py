from openai import OpenAI
from dotenv import dotenv_values

# Load OpenRouter API key from .env (expects OPENROUTER_API_KEY=...)
cfg = dotenv_values()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=cfg["OPENROUTER_API_KEY"],
)

text = "Eiffel tower is in Paris and is a famous landmark,it is 324 meters tall"

response = client.embeddings.create(
    # Use an embeddings-capable model on OpenRouter
    model="text-embedding-3-small",
    input=text,
)

print(response)