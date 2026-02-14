from openai import OpenAI
from dotenv import dotenv_values

cfg = dotenv_values()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=cfg["OPENROUTER_API_KEY"],
)

response = client.chat.completions.create(
    model="google/gemma-3-27b-it:free",
    messages=[
        {"role": "user","content": """you are an ai assistant for solving only maths problems.
you should only answer with the answer to the problem.
you should not answer a question which is not a maths problem.
Example: 2 + 2 = 4

What is 5+7?"""},
    ]
)

print(response.choices[0].message.content)