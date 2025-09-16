import json
import logging
from typing import Any
from .config import client

logger = logging.getLogger(__name__)

def get_icd_codes(treatment: str) -> Any:
    """Retrieve ICD-10 codes for a treatment/procedure."""
    if not treatment or treatment == "Unknown":
        return "Unknown"

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": (
                        f"Provide ICD-10 codes for: {treatment}. "
                        "Return JSON list of codes only."
                    ),
                }
            ],
            temperature=0.0,
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        logger.error("ICD lookup error: %s", e)
        return "Unknown"
