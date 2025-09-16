import json
import logging
from typing import Dict, Any
from .config import client

logger = logging.getLogger(__name__)

def extract_info_with_openai(transcription: str) -> Dict[str, Any]:
    """Extracts age and recommended treatment from a transcription."""
    messages = [
        {
            "role": "system",
            "content": (
                "You are a healthcare professional extracting patient data. "
                "Always return both age and recommended treatment. "
                "If missing, return 'Unknown'."
            ),
        },
        {
            "role": "user",
            "content": f"Extract age and treatment from transcription:\n{transcription}",
        },
    ]

    tools = [
        {
            "type": "function",
            "function": {
                "name": "extract_medical_data",
                "description": "Get age and treatment from input text.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "Age": {"type": "integer"},
                        "Recommended Treatment/Procedure": {"type": "string"},
                    },
                },
            },
        }
    ]

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=tools,
        )
        args = response.choices[0].message.tool_calls[0].function.arguments
        return json.loads(args)
    except Exception as e:
        logger.error("OpenAI extract error: %s", e)
        return {"Age": "Unknown", "Recommended Treatment/Procedure": "Unknown"}
