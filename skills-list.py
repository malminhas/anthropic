import os
import anthropic

api_key = os.environ.get("ANTHROPIC_PLATFORM_KEY")
if not api_key:
    raise ValueError("ANTHROPIC_PLATFORM_KEY environment variable not set")

client = anthropic.Anthropic(api_key=api_key)

try:
    # List Anthropic-managed Skills
    skills = client.beta.skills.list(
        source="anthropic",
        betas=["skills-2025-10-02"]
    )

    print(f"\nFound {len(skills.data)} Anthropic-managed skills:\n")
    for skill in skills.data:
        print(f"• {skill.display_title} (ID: {skill.id})")
except Exception as e:
    print(f"Error fetching skills: {e}")