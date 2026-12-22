import asyncio
from app.ai.llm_client import llm_client


async def main():
    result = await llm_client.chat_completion(
        system_prompt="You are a helpful assistant. Reply in one short line only.",
        user_prompt="Say exactly: AI connection successful",
        json_mode=False,
    )
    print(result)


if __name__ == "__main__":
    asyncio.run(main())