import logging
from datetime import datetime, timezone
from motor.motor_asyncio import AsyncIOMotorClient
from app.config import Config

logger = logging.getLogger(__name__)

class DBService:
    """Service to handle MongoDB operations asynchronously."""
    
    _client: AsyncIOMotorClient = None
    _db = None
    _mock_history = []
    _default_template = "You are an expert in education domain. Answer the following: {{userInput}}"

    @classmethod
    async def connect(cls):
        """Initialize the MongoDB client and database connection."""
        if Config.USE_MOCK_DB:
            logger.info("Using Mock Database mode")
            return

        if cls._client is None:
            try:
                cls._client = AsyncIOMotorClient(Config.MONGODB_URI)
                cls._db = cls._client[Config.DB_NAME]
                
                # Check connection
                await cls._client.admin.command('ping')
                logger.info("Successfully connected to MongoDB")
            except Exception as e:
                logger.error(f"Failed to connect to MongoDB: {e}")
                raise

    @classmethod
    async def disconnect(cls):
        """Close the MongoDB connection."""
        if cls._client:
            cls._client.close()
            cls._client = None
            logger.info("MongoDB connection closed")

    @classmethod
    async def get_prompt_template(cls, prompt_id: str):
        """Fetch a prompt template from the 'prompts' collection."""
        if Config.USE_MOCK_DB:
            logger.info(f"Mock: Returning default template for {prompt_id}")
            return cls._default_template

        try:
            collection = cls._db[Config.PROMPTS_COLLECTION]
            prompt_doc = await collection.find_one({"_id": prompt_id})
            if not prompt_doc:
                logger.warning(f"Prompt with ID {prompt_id} not found")
                return None
            return prompt_doc.get("template")
        except Exception as e:
            logger.error(f"Error fetching prompt template: {e}")
            raise

    @classmethod
    async def log_history(cls, user_input, final_prompt, ai_response):
        """Store interaction history in the 'history' collection."""
        history_doc = {
            "userInput": user_input,
            "finalPrompt": final_prompt,
            "aiResponse": ai_response,
            "timestamp": datetime.now(timezone.utc)
        }

        if Config.USE_MOCK_DB:
            cls._mock_history.append(history_doc)
            logger.info(f"Mock: Logged history (Total: {len(cls._mock_history)})")
            return "mock_id_" + str(len(cls._mock_history))

        try:
            collection = cls._db[Config.HISTORY_COLLECTION]
            result = await collection.insert_one(history_doc)
            return result.inserted_id
        except Exception as e:
            logger.error(f"Error logging history: {e}")
            raise
