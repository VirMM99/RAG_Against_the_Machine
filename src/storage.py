import json
from pathlib import Path



def save_chunks(chunks: list[dict[str, str | int]], output_path: Path) -> None:
    """Save the fragments in a JSON path"""
    # Create the folder where to save the JSON
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(chunks, file)



def load_chunks(input_path: Path) -> list[dict[str, str | int]]:
    """Read the JSON and recover the fragments"""
    with open(input_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data