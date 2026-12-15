import os
import requests
from dotenv import load_dotenv

load_dotenv()

def generate_answer(question, context=None, instructions='Give substantial answer.'):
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
    response.raise_for_status()
    return response.json()['choices'][0]['message']['content']

def answer_question(question, context, instuctions='Give substantial answer.'):
    if not context or not context.strip():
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