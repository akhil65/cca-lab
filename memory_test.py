from anthropic import Anthropic

client = Anthropic()

def ask(text):
    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=100,
        messages=[
            {"role": "user", "content": text}
        ],
    )
    return response.content[0].text

print("CALL 1:", ask("My name is Akhil. Remember it."))
print("CALL 2:", ask("What is my name?"))
