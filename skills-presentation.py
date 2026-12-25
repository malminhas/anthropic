import anthropic
import os

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_PLATFORM_KEY")
)

# Create a message with the PowerPoint Skill
# If you remove the skill from the container (empty skills array), 
# Claude can still automatically detect and use Anthropic's 
# built-in skills like pptx when code execution is enabled.
# It doesn't work with the sill enabled in skills array.
response = client.beta.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=16000,
    betas=["code-execution-2025-08-25", "skills-2025-10-02"],
    container={
        "skills": [
            {
            "type": "anthropic",
            "skill_id": "pptx", 
            "version": "latest"
            }
        ]
    },
    messages=[{
        "role": "user",
        "content": "Create a presentation about renewable energy with 5 slides"
    }],
    tools=[{
        "type": "code_execution_20250825",
        "name": "code_execution"
    }]
)

print(response.content)
