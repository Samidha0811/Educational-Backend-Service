import logging
from flask import Blueprint, request, jsonify
from app.services.db_service import DBService
from app.services.openai_service import OpenAIService

logger = logging.getLogger(__name__)
question_bp = Blueprint("question", __name__)

PROMPT_ID = "Education_Prompt"

@question_bp.route("/ask", methods=["POST"])
async def ask_question():
    """
    Handle a single user question.
    """
    try:
        data = request.get_json()
        user_input = data.get("userInput")

        if not user_input:
            return jsonify({"error": "userInput is required"}), 400

        # 1. Fetch prompt template
        template = await DBService.get_prompt_template(PROMPT_ID)
        if not template:
            return jsonify({"error": f"Template '{PROMPT_ID}' not found in database"}), 500

        # 2. Replace {{userInput}} dynamically
        final_prompt = template.replace("{{userInput}}", user_input)

        # 3. Call OpenAI API
        ai_response = await OpenAIService.get_chat_completion(final_prompt)

        # 4. Store in history collection
        await DBService.log_history(user_input, final_prompt, ai_response)

        # 5. Return response
        return jsonify({"response": ai_response}), 200

    except Exception as e:
        logger.error(f"Error in /ask: {e}")
        return jsonify({"error": "Internal server error"}), 500


@question_bp.route("/ask-batch", methods=["POST"])
async def ask_batch_questions():
    """
    Handle multiple user questions in parallel.
    """
    try:
        data = request.get_json()
        inputs = data.get("inputs")

        if not inputs or not isinstance(inputs, list):
            return jsonify({"error": "inputs list is required"}), 400

        # 1. Fetch prompt template
        template = await DBService.get_prompt_template(PROMPT_ID)
        if not template:
            return jsonify({"error": f"Template '{PROMPT_ID}' not found in database"}), 500

        # 2. Prepare all prompts
        final_prompts = [template.replace("{{userInput}}", inp) for inp in inputs]

        # 3. Call OpenAI API for each input independently and in parallel
        ai_responses = await OpenAIService.get_batch_completions(final_prompts)

        # 4. Store each in history (can be done in parallel too)
        history_tasks = [
            DBService.log_history(inp, prompt, res)
            for inp, prompt, res in zip(inputs, final_prompts, ai_responses)
        ]
        import asyncio
        await asyncio.gather(*history_tasks)

        # 5. Return responses in same order
        return jsonify({"responses": ai_responses}), 200

    except Exception as e:
        logger.error(f"Error in /ask-batch: {e}")
        return jsonify({"error": "Internal server error"}), 500
