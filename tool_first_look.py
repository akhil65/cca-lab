from anthropic import Anthropic

client = Anthropic()

WEATHER_TOOL = {
    "name": "get_weather",
    "description": "Get the current temperature in a given city. Use this whenever the user asks about current weather or temperature anywhere.",
    "input_schema": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "The city name, for example 'Paris' or 'Dallas'.",
            },
        },
        "required": ["city"],
    },
}

response = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=500,
    tools=[WEATHER_TOOL],
    messages=[
        {"role": "user", "content": "What is the temperature in Dallas right now?"}
    ],
)

print("stop_reason:", response.stop_reason)
print()

for block in response.content:
    print("--- block ---")
    print("type:", block.type)
    if block.type == "text":
        print("text:", block.text)
    if block.type == "tool_use":
        print("tool name:", block.name)
        print("tool input:", block.input)
        print("tool_use_id:", block.id)
