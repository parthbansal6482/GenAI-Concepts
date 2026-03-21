import json
from openai import OpenAI
from dotenv import dotenv_values
import requests

# Load API key
cfg = dotenv_values()

def create_client_and_model():
    provider = cfg.get("LLM_PROVIDER", "openrouter").lower()

    if provider == "groq":
        return (
            OpenAI(
                base_url="https://api.groq.com/openai/v1",
                api_key=cfg["GROQ_API_KEY"],
            ),
            cfg.get("GROQ_MODEL", "llama-3.3-70b-versatile"),
        )

    # Default provider: OpenRouter
    return (
        OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=cfg["OPENROUTER_API_KEY"],
        ),
        cfg.get("OPENROUTER_MODEL", "openrouter/free"),
    )

client, model_name = create_client_and_model()

def get_weather(city: str):
    print("🔨Tool called: get_weather",city)
    url = f"https://wttr.in/{city}?format=%C+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return "the weather for " + city + " is " + response.text
    
    return "Something went wrong while calling the tool"


available_tools = {
    "get_weather": {
        "fn":get_weather,
        "description":"Takes a city name as input and returns current weather of the city"
    }
}

system_prompt = f"""You are a helpful AI assistant who is specialized in resolving user query.You work on start,plan,action,observe mode. for the given user query and available tools, plan the step by step execution, based on the planning,select the relevant tool from the available tool.  and based on the tool selection you perform an action to solve the query. wait for the observation and based on the observation from the tool call resolve the query.

Rules:
-follow the output JSON fromat
-always perform one step at a time and wait for next input
-carefully analyze the user query

Output JSON format:
{{
    "step": "string",
    "content": "string",
    "function": "the name of function if the step is action",
    "input": "The input parameter for the function"
}}

Available tools:
- get_weather: Takes a city name as input and returns current weather of the city

Example:
User Query: what's the weather like in new york?
Output: {{"step":"plan","content":"the user is interested in weather data of new york."}}
Output: {{"step":"plan","content":"from the available tools i should call get_weather"}}
Output: {{"step":"action","function":"get_weather","input":"new york"}}
Output: {{"step":"observe","output":"12 degree celsius"}}
Output: {{"step":"output","content":"the weather for new york seems to be 12"}}"""


messages = [
    {'role': 'system','content': system_prompt},
]
user_query = input("> ")
messages.append({'role': 'user', 'content': user_query})

while True:
    response = client.chat.completions.create(
        model=model_name,
        response_format={"type":"json_object"},
        messages=messages,
    )
    parsed_output = json.loads(response.choices[0].message.content)
    messages.append({'role': 'assistant','content': json.dumps(parsed_output)})

    if parsed_output.get('step') == 'plan':
        print(f"🧠:{parsed_output.get('content')}")
        continue
    if parsed_output.get('step') == 'action':
        tool_name = parsed_output.get('function')
        tool_input = parsed_output.get('input')

        if available_tools.get(tool_name , False) != False:
            output = available_tools[tool_name].get('fn')(tool_input)
            messages.append({'role': 'assistant','content': json.dumps({'step': 'observe','output': output})})
            continue

    if parsed_output.get('step') == 'output':
        print(f"💡:{parsed_output.get('content')}")
        break
   