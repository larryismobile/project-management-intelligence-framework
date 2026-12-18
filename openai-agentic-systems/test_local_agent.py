import asyncio

from openai import AsyncOpenAI
from agents import (
    Agent,
    Runner,
    OpenAIChatCompletionsModel,
    set_tracing_disabled
)

# Disable OpenAI cloud tracing.
set_tracing_disabled(True)

# Connect to our local LM Studio server.
local_client = AsyncOpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio"
)

# Configure our local model for the Agents SDK.
local_model = OpenAIChatCompletionsModel(
    model="openai/gpt-oss-20b",
    openai_client=local_client
)

# Define our first agent.
agent = Agent(
    name="Local Test Agent",
    instructions=(
        "You are a test agent. "
        "Respond clearly and concisely."
    ),
    model=local_model
)

# Execute the agent.
async def main():
    result = await Runner.run(
        agent,
        "Reply with exactly: Local agent execution successful."
    )

    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())