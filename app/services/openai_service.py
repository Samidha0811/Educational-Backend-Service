import logging
import asyncio
from openai import AsyncOpenAI
from app.config import Config

logger = logging.getLogger(__name__)

class OpenAIService:
    """Service to handle OpenAI API interactions asynchronously."""
    
    _client: AsyncOpenAI = None

    @classmethod
    def get_client(cls):
        """Initialize the OpenAI client if not already done."""
        if cls._client is None:
            cls._client = AsyncOpenAI(api_key=Config.OPENAI_API_KEY)
        return cls._client

    @classmethod
    async def get_chat_completion(cls, prompt: str):
        """
        Call OpenAI Chat API with the final prompt.
        """
        if Config.USE_MOCK_DB:
            logger.info("Mocking OpenAI chat completion")
            # Simulate a slight delay for realism
            await asyncio.sleep(0.5)
            return f"[MOCK] This is a simulated response to your prompt: \"{prompt[:50]}...\""

        try:
            client = cls.get_client()
            response = await client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            ai_output = response.choices[0].message.content
            return ai_output
        except Exception as e:
            logger.error(f"OpenAI API error: {e}")
            raise

    @classmethod
    async def get_batch_completions(cls, prompts: list):
        """
        Process multiple prompts independently and in parallel.
        """
        tasks = [cls.get_chat_completion(prompt) for prompt in prompts]
        return await asyncio.gather(*tasks)
