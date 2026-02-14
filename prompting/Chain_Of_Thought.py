from openai import OpenAI
from dotenv import dotenv_values

# Load API key
cfg = dotenv_values()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=cfg["OPENROUTER_API_KEY"],
)

# Take input from user
user_question = input("Ask me anything: ")

response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "system",
            "content": """You are an intelligent AI assistant.

Think step by step before answering.
Break down complex problems carefully.
Do NOT show your chain-of-thought reasoning.
Provide only the final clear answer.
"""
        },
        {
            "role": "user",
            "content": user_question
        }
    ],
    temperature=0.3
)

print("\nAI Response:\n")
print(response.choices[0].message.content)
