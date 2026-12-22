from anthropic import Anthropic

client = Anthropic()

response = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1000,
    messages=[
        {"role": "user", "content": "Review this line of code: password = 'admin123'"}
    ],
)

print("stop_reason:", response.stop_reason)
print("blocks:", len(response.content))

for block in response.content:
    if block.type == "text":
        print(block.text)
