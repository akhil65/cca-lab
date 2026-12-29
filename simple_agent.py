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
    fake_readings = {
        "Dallas": "31C and sunny",
        "Paris": "8C and raining",
        "Tokyo": "12C and cloudy",
    }
    return fake_readings.get(city, "no data available for that city")

def run_agent(question, max_turns=10):
    conversation = [{"role": "user", "content": question}]

    for turn in range(max_turns):
        print("--- turn", turn, "---")
        response = client.messages.create(
            model="claude-sonnet-5",
            max_tokens=1000,
            tools=[WEATHER_TOOL],
            messages=conversation,
        )
        print("stop_reason:", response.stop_reason)

        if response.stop_reason == "end_turn":
            for block in response.content:
                if block.type == "text":
                    return block.text
            return "(finished with no text)"

        if response.stop_reason == "tool_use":
            conversation.append({"role": "assistant", "content": response.content})
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    answer = get_weather(block.input["city"])
                    print("  ran", block.name, block.input, "->", answer)
                    results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": answer,
                    })
            conversation.append({"role": "user", "content": results})
            continue

        return "(stopped for another reason: " + str(response.stop_reason) + ")"

    return "(hit the safety limit of " + str(max_turns) + " turns)"

print(run_agent("Compare the weather in Dallas, Paris and Tokyo. Which is warmest?"))
