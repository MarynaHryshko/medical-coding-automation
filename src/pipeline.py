import logging
from typing import List, Dict, Any
import pandas as pd
from .extractor import extract_info_with_openai
from .icd_matcher import get_icd_codes

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

def process_transcriptions(input_file: str, output_file: str) -> None:
    """Run the pipeline: transcription → extract info → ICD codes → CSV."""
    logger.info("Loading %s", input_file)
    df = pd.read_csv(input_file)
    processed: List[Dict[str, Any]] = []

    for _, row in df.iterrows():
        transcription = row.get("transcription", "")
        specialty = row.get("medical_specialty", "Unknown")

        extracted = extract_info_with_openai(transcription)
        icd_codes = get_icd_codes(extracted.get("Recommended Treatment/Procedure"))

        extracted["Medical Specialty"] = specialty
        extracted["ICD Code"] = icd_codes
        processed.append(extracted)

    pd.DataFrame(processed).to_csv(output_file, index=False)
    logger.info("Results saved to %s", output_file)


if __name__ == "__main__":
    process_transcriptions("data/transcriptions.csv", "output.csv")
