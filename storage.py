import json
from datetime import datetime
from pathlib import Path


OUTPUT_DIRECTORY = Path("interviews")


def save_interview(interview_data: dict) -> str:
    OUTPUT_DIRECTORY.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = OUTPUT_DIRECTORY / f"interview_{timestamp}.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(
            interview_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    return str(file_path)