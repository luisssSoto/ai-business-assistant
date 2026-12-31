import os
from openai import OpenAI

MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")

def ask_ai(question: str) -> str:
    client = OpenAI()
    response = client.responses.create(
        model=MODEL, 
        instructions="You are a helpful business assistant. Answer in simple, clear English.",
        input=question)
    return response.output_text