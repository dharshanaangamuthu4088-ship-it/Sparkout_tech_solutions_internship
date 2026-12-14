
from google import genai
from google.genai import types

from config import GEMINI_API_KEY


# Create Gemini client only when API key is available
client = (
    genai.Client(api_key=GEMINI_API_KEY)
    if GEMINI_API_KEY
    else None
)


SYSTEM_PROMPT = """
You are GREETZY AI, a friendly and helpful AI assistant.

Instructions:
1. Give clear and simple answers.
2. Be polite and professional.
3. If you do not know something, say so.
4. Never invent facts.
5. Keep answers easy to understand.
6. Protect user privacy.
7. Do not ask users to share passwords or secret keys.
"""


def convert_messages(messages):

    conversation = []

    for message in messages:

        role = (
            "model"
            if message["role"] == "assistant"
            else "user"
        )

        conversation.append(
            types.Content(
                role=role,
                parts=[
                    types.Part.from_text(
                        text=message["content"]
                    )
                ]
            )
        )

    return conversation


def generate_reply(messages):

    if client is None:
        raise ValueError("Gemini API key is not configured")

    conversation = convert_messages(messages)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=conversation,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.7,
            max_output_tokens=500
        )
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return response.text


def generate_stream(messages):

    if client is None:
        raise ValueError("Gemini API key is not configured")

    conversation = convert_messages(messages)

    response_stream = client.models.generate_content_stream(
        model="gemini-3.5-flash-lite",
        contents=conversation,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.7,
            max_output_tokens=500
        )
    )

    for chunk in response_stream:

        if chunk.text:
            yield chunk.text
