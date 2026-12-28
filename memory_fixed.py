from anthropic import Anthropic

client = Anthropic()

conversation = []

def ask(text):
    conversation.append({"role": "user", "content": text})
    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=100,
        messages=conversation,
    )
    reply = response.content[0].text
    conversation.append({"role": "assistant", "content": reply})
    print("  input tokens sent:", response.usage.input_tokens)
    print("  turns now in list:", len(conversation))
    return reply

print("CALL 1:", ask("My name is Akhil. Remember it."))
print("CALL 2:", ask("What is my name?"))
