import json
import asyncio
import aiohttp

BASE_URL = "http://localhost:5000"

async def test_ask():
    print("\n--- Testing /ask ---")
    payload = {"userInput": "What is the importance of early childhood education?"}
    async with aiohttp.ClientSession() as session:
        async with session.post(f"{BASE_URL}/ask", json=payload) as response:
            print(f"Status: {response.status}")
            data = await response.json()
            print(f"Response: {json.dumps(data, indent=2)}")

async def test_ask_batch():
    print("\n--- Testing /ask-batch ---")
    payload = {
        "inputs": [
            "Why is STEM important?",
            "How to improve literacy rates?",
            "Benefits of music in schools"
        ]
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(f"{BASE_URL}/ask-batch", json=payload) as response:
            print(f"Status: {response.status}")
            data = await response.json()
            print(f"Responses Count: {len(data.get('responses', []))}")
            print(f"Responses: {json.dumps(data, indent=2)}")

if __name__ == "__main__":
    # Note: This test script requires the server to be running and a valid DB/API setup.
    # It's intended as a template for verification.
    print("Verification script ready. Run the server first and ensure MongoDB has the 'Education_Prompt' template.")
