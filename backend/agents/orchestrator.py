
from agents.gemini_client import generate_response


AGENT_DESCRIPTIONS = """
- notes: Create, organize, summarize, or retrieve study notes.
- quiz: Generate questions, practice MCQs, or take a quiz.
- doubt: Explain concepts or solve problems step by step.
- planner: Create study schedules, tasks, and revision plans.
"""


async def classify_agent(message: str) -> str:

    system_prompt = f"""
You are an intelligent router for a multi-agent study assistant.

Choose the most suitable agent for the user's request.

Agent descriptions:
{AGENT_DESCRIPTIONS}

Reply with ONLY one word:
notes, quiz, doubt, or planner.
"""

    response = await generate_response(
        system_prompt,
        [],
        message
    )

    agent = response.strip().lower().split()[0]

    if agent in ["notes", "quiz", "doubt", "planner"]:
        return agent

    return "doubt"
