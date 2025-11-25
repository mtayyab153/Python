from openai import OpenAI
from openai.types.chat import ChatCompletionMessage, ChatCompletionAssistantMessageParam
import rich
import json

client = OpenAI(
    api_key="api_key",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

def get_weather(city):
    # Simulate a function that fetches weather data
    response = {
        "city": city,
        "weather": "sunny",
        "temperature": "25°C"
    }
    # return f"The current weather in {city} is sunny with a temperature of 25°C."
    return response

weather_function_description = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the current weather for a given city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The name of the city to get the weather for."
                }
            },
            "required": ["city"]
        }
    }
}
messages = [
        {
            "role": "user",
            "content": "What is the current weather in Karachi?"
        }
    ]
response = client.chat.completions.create(
    model="gemini-2.0-flash",
    messages=messages,
    tools=[weather_function_description],
    # function_call="auto"
    
)
rich.print(response)
assistant_message = ChatCompletionAssistantMessageParam(
    role="assistant",
    tool_calls=[response.choices[0].message.tool_calls[0].model_dump()],
    content=None

)
messages.append(assistant_message)
# id = response.choices[0].message.tool_calls[0].id

# print(response.choices[0].message.content)
# rich.print(response)
# rich.print(response.choices[0].message)  # Should print the flight status for AA123


params_dict = json.loads(response.choices[0].message.tool_calls[0].function.arguments)

# rich.print(type(params_dict))  # Should print the parameters for the function call

api_response = get_weather(params_dict['city'])
messages.append({
    "role": "tool",
    "tool_call_id": '',
    "content": str(api_response)
})
messages.append({"role": "user", "content": "change your response in haiku form"})
# rich.print(messages)  # Should print the messages including the tool call and its response
rich.print(messages)  # Should print the messages including the tool call and its response
response = client.chat.completions.create(
    model="gemini-2.0-flash",
    messages=messages,
    tools=[weather_function_description],
    # function_call="auto"
    
)
rich.print(response)  # Should print the weather information for Karachi 
# rich.print(api_response)  # Should print the weather information for Karachi

print(response.choices[0].message.content)


# What is the current weather in Karachi?