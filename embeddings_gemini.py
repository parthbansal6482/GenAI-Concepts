from dotenv import dotenv_values
from google import genai

cfg = dotenv_values()
client = genai.Client(api_key=cfg["GEMINI_API_KEY"])
text = "Eiffel tower is in Paris and is a famous landmark,it is 324 meters tall"
response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=text,
)

print(response.embeddings[0].values)