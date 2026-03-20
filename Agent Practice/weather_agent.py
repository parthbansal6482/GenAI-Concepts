import json
from openai import OpenAI
from dotenv import dotenv_values

# Load API key
cfg = dotenv_values()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=cfg["OPENROUTER_API_KEY"],
)

def get_weather(city: str):
    return f"The weather for {city} is sunny."

system_prompt = """You are a helpful AI assistant who is specialized in resolving user query.You work on start,plan,action,observe mode. for the given user query and available tools, plan the step by step execution, based on the planning,select the relevant tool from the available tool.  and based on the tool selection you perform an action to solve the query. wait for the observation and based on the observation from the tool call resolve the query.

Rules:
-follow the output JSON fromat
-always perform one step at a time and wait for next input
-carefully analyze the user query

Output JSON format:
{{
    "step": "string",
    "content": "string"
    "function": "the name of function if the step is action",
    "input": "The input parameter for the function"
}}

Example:
User Query: what's the weather like in new york?
Output: {{"step":"plan","content","the user is interested in weather data of new york."}}
Output: {{"step":"plan","content","from the available tools i should call get_weather"}}
Output: {{"step":"action","function","get_weather","input":"new york"}}
Output: {{"step":"observe","output","12 degree celsius"}}
Output: {{"step":"output","content","the weather for new york seems to be 12"}}"""

response = client.chat.completions.create(
    model="openrouter/free",
    response_format={"type":"json_object"},
    messages=[
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": "What is the weather like in Gurugram?"
        }
    ],
    temperature=0.3
)

print("\nAI Response:\n")
print(response.choices[0].message.content)
