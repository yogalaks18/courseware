import os
from typing import Optional

from openai import OpenAI


def get_client(api_key: Optional[str] = None) -> OpenAI:
    key = api_key or os.getenv("OPENAI_API_KEY")
    if not key:
        raise ValueError("OPENAI_API_KEY is not set. Export it before running GenAI notebooks.")
    return OpenAI(api_key=key)


def simple_chat(prompt: str, model: str = "gpt-4o-mini") -> str:
    client = get_client()
    response = client.responses.create(
        model=model,
        input=prompt,
        temperature=0.2,
    )
    return response.output_text
