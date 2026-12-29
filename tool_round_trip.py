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

def get_weather(city):
    fake_readings = {"Dallas": "31C and sunny", "Paris": "8C and raining"}
    return fake_readings.get(city, "no data available for that city")

conversation = [
    {"role": "user", "content": "What is the temperature in Dallas right now?"}
]

print("=== FIRST CALL ===")
first = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=500,
    tools=[WEATHER_TOOL],
    messages=conversation,
)
print("stop_reason:", first.stop_reason)

conversation.append({"role": "assistant", "content": first.content})

results = []
for block in first.content:
    if block.type == "tool_use":
        print("Claude asked for:", block.name, "with input", block.input)
        answer = get_weather(block.input["city"])
        print("Our program answered:", answer)
        results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": answer,
        })

conversation.append({"role": "user", "content": results})

print()
print("=== SECOND CALL ===")
second = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=500,
    tools=[WEATHER_TOOL],
    messages=conversation,
)
print("stop_reason:", second.stop_reason)
for block in second.content:
    if block.type == "text":
        print("final answer:", block.text)
