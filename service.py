import os
import requests
from dotenv import load_dotenv
import logging
import time

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

load_dotenv()

def generate_answer(question, context=None, instructions='Give substantial answer.'):
    logger.info("Sending request to OpenRouter API...")
    start  = time.monotonic()
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
        },
        json = {
            "model": os.getenv("OPENROUTER_MODEL"),
            "messages": [
                {
                    "role": 'system',
                    'content': instructions
                },
                {
                    "role": 'user',
                    'content': f'Question: {question}\nContext: {context}'
                }
            ]
        },
        timeout=30
    )
    duration = time.monotonic() - start
    logger.info("Received response from OpenRouter API.")
    logger.info(f"Request duration: {duration:.2f} seconds")
    data = response.json()
    usage = data.get('usage', {})
    logger.info(f"Token usage: {usage}")
    response.raise_for_status()
    return response.json()['choices'][0]['message']['content']

def answer_question(question, context, instuctions='Give substantial answer.'):
    if not context or not context.strip():
        logger.warning("Context is missing or empty. Cannot generate answer.")
        return {
            "answer": None,
            'status': 'needs_context',
            'references': []
        }

    answer = generate_answer(
        question=question,
        context=context,
        instructions=instuctions
    )
    return {
        "answer": answer,
        'status': 'answered',
        'references': []  
    }