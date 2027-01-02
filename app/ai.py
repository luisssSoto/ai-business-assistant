import os
from openai import OpenAI, OpenAIError
from pydantic import BaseModel

class AIServiceError(Exception):
    pass

MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")

def ask_ai(question: str, history: list[dict]) -> str:
    messages = history[-10:] + [{"role": "user", "content": question}]
    try:
        client = OpenAI()
        response = client.responses.create(
            model = MODEL, 
            instructions = "You are a helpful business assistant. Answer in simple, clear English.",
            input = messages
            )
        return response.output_text
    except OpenAIError as error:
        raise AIServiceError("AI Service unavailable") from error

class SummaryResult(BaseModel):
    summary: str
    key_points: list[str]
    action_items: list[str]

def summarize_text(text: str) -> SummaryResult:
    try:
        client = OpenAI()
        response = client.responses.parse(
            model = MODEL,
            instructions = (
                "Summarize the text for a business team. "
                "Write the summary in two or three sentences. "
                "List the key points and the action items. "
                "If there are no action items, return an empty list."
            ),
            input = text,
            text_format = SummaryResult
        )
        return response.output_parsed
    except OpenAIError as error:
        raise AIServiceError("AI Service unavailable") from error