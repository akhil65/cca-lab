from anthropic import Anthropic

client = Anthropic()

QUESTION = "Review this line of code: password = 'admin123'"

SYSTEM = (
    "You are a terse security reviewer. "
    "Reply with exactly one sentence naming the single most serious issue. "
    "No headings, no bullet points, no suggested fixes, no follow-up questions."
)

no_system = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=300,
    messages=[{"role": "user", "content": QUESTION}],
)

with_system = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=300,
    system=SYSTEM,
    messages=[{"role": "user", "content": QUESTION}],
)

print("=== WITHOUT SYSTEM PROMPT ===")
print(no_system.content[0].text)
print()
print("=== WITH SYSTEM PROMPT ===")
print(with_system.content[0].text)
print()
print("input tokens without system:", no_system.usage.input_tokens)
print("input tokens with system:   ", with_system.usage.input_tokens)
print("output tokens without system:", no_system.usage.output_tokens)
print("output tokens with system:   ", with_system.usage.output_tokens)
