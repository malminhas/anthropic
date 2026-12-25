import anthropic
import os

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_PLATFORM_KEY")
)

# Test with code execution tool
response = client.beta.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=16000,
    betas=["code-execution-2025-08-25", "skills-2025-10-02"],
    messages=[{
        "role": "user",
        "content": "Hello, can you see any skills available?"
    }],
    tools=[{
        "type": "code_execution_20250825",
        "name": "code_execution"
    }]
)

print(response.content)
