from openai import OpenAI
from dotenv import dotenv_values

# Load API key
cfg = dotenv_values()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=cfg["OPENROUTER_API_KEY"],
)

response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "system",
            "content": """Context:
                        - I'm the founder of a tech startup called "EduAI"
                        - We've built an AI-powered personalized learning platform for K-12 students
                        - We've been operating for 18 months with 50,000 active users
                        - Monthly recurring revenue: $100,000
                        - We're seeking Series A funding of $5 million
                        - Target investors: education-focused VCs
                        - Use cases: Helps students learn at their own pace, identifies knowledge gaps, provides custom practice problems

                        Task: Draft an executive summary for our Series A pitch deck."""
        }
    ],
    temperature=0.3
)

print("\nAI Response:\n")
print(response.choices[0].message.content)
