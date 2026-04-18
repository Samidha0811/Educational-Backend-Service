import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from app.config import Config

async def init_mongodb():
    if Config.USE_MOCK_DB:
        print("Mock Mode is enabled. Skipping MongoDB initialization.")
        return

    print("Connecting to MongoDB...")
    client = AsyncIOMotorClient(Config.MONGODB_URI)
    db = client[Config.DB_NAME]
    
    prompt_collection = db[Config.PROMPTS_COLLECTION]
    
    # Define the required prompt template
    init_prompt = {
        "_id": "Education_Prompt",
        "template": "You are an expert in education domain. Answer the following: {{userInput}}"
    }
    
    try:
        # Check if it already exists
        existing = await prompt_collection.find_one({"_id": init_prompt["_id"]})
        
        if existing:
            print("Prompt template 'Education_Prompt' already exists. Updating it...")
            await prompt_collection.replace_one({"_id": init_prompt["_id"]}, init_prompt)
        else:
            print("Inserting 'Education_Prompt' template...")
            await prompt_collection.insert_one(init_prompt)
            
        print("Successfully initialized MongoDB data!")
        
    except Exception as e:
        print(f"Error initializing database: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    # Ensure standard environment variables are loaded
    Config.validate()
    asyncio.run(init_mongodb())
