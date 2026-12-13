
from google import genai
from google.genai import types

from config import settings


# Initialize Gemini client
client = genai.Client(
    api_key=settings.gemini_api_key
)


def format_history(history: list[dict]) -> str:
    """Convert previous chat messages into readable conversation."""

    if not history:
        return ""

    conversation = []

    for item in history[-10:]:
        role = str(
            item.get("role", item.get("sender", "user"))
        ).lower()

        message = (
            item.get("content")
            or item.get("message")
            or item.get("text")
            or ""
        )

        if not isinstance(message, str) or not message.strip():
            continue

        if role in ("assistant", "ai", "model"):
            role = "Assistant"
        else:
            role = "User"

        conversation.append(f"{role}: {message}")

    return "\n".join(conversation)


async def generate_response(
    system_instruction: str,
    history: list[dict],
    message: str
) -> str:
    """Generate AI response using Gemini."""

    previous_messages = format_history(history)

    prompt = ""

    if previous_messages:
        prompt += (
            f"Previous conversation:\n"
            f"{previous_messages}\n\n"
        )

    prompt += f"Current user message:\n{message}"

    response = await client.aio.models.generate_content(
        model=settings.model,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            max_output_tokens=settings.max_tokens,
            temperature=0.7,
        ),
    )

    return response.text or "Sorry, I couldn't generate a response."
