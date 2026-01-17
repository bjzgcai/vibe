import os
from anthropic import Anthropic
from dotenv import load_dotenv

# Load environment variables
load_dotenv('.env.local')

# Initialize Anthropic client with OpenRouter
OPENROUTER_API_KEY = os.getenv('OPEN_ROUTER_API_KEY')

if not OPENROUTER_API_KEY:
    print("Warning: OPEN_ROUTER_API_KEY not found in environment variables")
    client = None
else:
    # Note: OpenRouter uses a different API format than Anthropic
    # We'll use the Anthropic client but with OpenRouter's base URL
    client = Anthropic(
        api_key=OPENROUTER_API_KEY,
        base_url="https://openrouter.ai/api/v1"
    )

async def chat_with_ai(message: str, context: str | None = None) -> str:
    """
    Chat with Claude AI assistant

    Args:
        message: User's message
        context: Optional context (e.g., current file content)

    Returns:
        AI's response
    """
    if not client:
        return "AI assistant is not configured. Please set OPEN_ROUTER_API_KEY in .env.local"

    try:
        # Build the prompt with context if available
        full_prompt = message
        if context:
            full_prompt = f"Context:\n{context}\n\nUser question: {message}"

        # Note: OpenRouter expects a different format
        # We'll use the standard Anthropic SDK format
        response = client.messages.create(
            model="anthropic/claude-3-5-sonnet-20241022",
            max_tokens=4096,
            messages=[
                {
                    "role": "user",
                    "content": full_prompt
                }
            ]
        )

        return response.content[0].text

    except Exception as e:
        print(f"Error calling AI: {str(e)}")
        return f"Error: {str(e)}"

async def generate_code(prompt: str) -> str:
    """
    Generate code based on a prompt

    Args:
        prompt: Description of the code to generate

    Returns:
        Generated code
    """
    if not client:
        return "AI assistant is not configured. Please set OPEN_ROUTER_API_KEY in .env.local"

    try:
        enhanced_prompt = f"""You are a helpful coding assistant. Generate clean, well-commented code based on the following requirements:

{prompt}

Return only the code without explanations, wrapped in appropriate syntax for the language."""

        response = client.messages.create(
            model="anthropic/claude-3-5-sonnet-20241022",
            max_tokens=4096,
            messages=[
                {
                    "role": "user",
                    "content": enhanced_prompt
                }
            ]
        )

        return response.content[0].text

    except Exception as e:
        print(f"Error generating code: {str(e)}")
        return f"Error: {str(e)}"

async def explain_code(code: str) -> str:
    """
    Explain what a piece of code does

    Args:
        code: The code to explain

    Returns:
        Explanation of the code
    """
    if not client:
        return "AI assistant is not configured. Please set OPEN_ROUTER_API_KEY in .env.local"

    try:
        prompt = f"""You are a helpful coding assistant. Explain what this code does in simple terms:

```
{code}
```

Provide a clear, concise explanation that covers:
1. What the code does
2. How it works
3. Any important details or best practices"""

        response = client.messages.create(
            model="anthropic/claude-3-5-sonnet-20241022",
            max_tokens=4096,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.content[0].text

    except Exception as e:
        print(f"Error explaining code: {str(e)}")
        return f"Error: {str(e)}"
