# Intucate Task - Flask MongoDB OpenAI Backend

A production-ready Flask application that interacts with MongoDB to fetch prompt templates and OpenAI to generate educational responses. Features include asynchronous batch processing and persistence of interaction history.

## Features
- **Single Question API (`/ask`)**: Fetches a template, processes input, and gets AI response.
- **Batch Question API (`/ask-batch`)**: Processes multiple inputs in parallel using `asyncio.gather`.
- **MongoDB Persistence**: Stores all interactions in a `history` collection.
- **Modular Architecture**: Clean separation of routes, services, and configuration.
- **Error Handling & Logging**: Comprehensive logging for debugging and production monitoring.

## Prerequisites
- Python 3.7+
- MongoDB instance (local or Atlas)
- OpenAI API Key

## Setup Instructions

1. **Clone the project and navigate to the directory**:
   ```bash
   cd Intucate_Task
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**:
   Update the `.env` file with your credentials:
   - `OPENAI_API_KEY`: Your OpenAI API Key.
   - `MONGODB_URI`: Your MongoDB connection string.

5. **Initialize MongoDB Data**:
   Ensure you have a document in the `prompts` collection (see "Example MongoDB Documents" below).

6. **Run the application**:
   ```bash
   python run.py
   ```

## Example MongoDB Documents

### `prompts` collection
```json
{
  "_id": "Education_Prompt",
  "template": "You are an expert in education domain. Answer the following: {{userInput}}"
}
```

## API Endpoints

### 1. `POST /ask`
**Body**:
```json
{
  "userInput": "Explain the concept of quantum physics to a 10-year-old."
}
```
**Response**:
```json
{
  "response": "..."
}
```

### 2. `POST /ask-batch`
**Body**:
```json
{
  "inputs": [
    "What is the capital of France?",
    "Explain photosynthesis.",
    "Solve 2+2."
  ]
}
```
**Response**:
```json
{
  "responses": ["...", "...", "..."]
}
```

## Project Structure
- `app/`: Main application package.
  - `routes/`: API endpoint definitions.
  - `services/`: Business logic (DB and OpenAI).
  - `config.py`: Environment configuration.
- `run.py`: Entry point.
- `requirements.txt`: Project dependencies.
- `.env`: Secret keys and environment settings.
