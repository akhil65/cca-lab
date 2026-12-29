from anthropic import Anthropic

client = Anthropic()

def first_text(response):
    for block in response.content:
        if block.type == "text":
            return block.text
    return "(no text block in this response)"

def try_messages(label, messages):
    print("===", label, "===")
    try:
        response = client.messages.create(
            model="claude-sonnet-5",
            max_tokens=100,
            messages=messages,
        )
        types = []
        for block in response.content:
            types.append(block.type)
        print("SUCCEEDED")
        print("block types:", types)
        print("reply:", first_text(response)[:150])
    except Exception as error:
        print("FAILED")
        print("error type:", type(error).__name__)
        print("error text:", error)
    print()

try_messages("A — normal, starts with user", [
    {"role": "user", "content": "Say the word banana."},
])

try_messages("B — starts with assistant", [
    {"role": "assistant", "content": "I am ready."},
    {"role": "user", "content": "Say the word banana."},
])

try_messages("C — two user turns in a row", [
    {"role": "user", "content": "Say the word banana."},
    {"role": "user", "content": "Actually, say the word apple instead."},
])

try_messages("D — empty messages list", [])
