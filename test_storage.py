from pathlib import Path
from src.storage import save_chunks, load_chunks

chunks = [
    {
        "file_path": "example.py",
        "first_character_index": 0,
        "last_character_index": 10,
        "text": "print('hi')"
    }
]

save_chunks(
    chunks,
    Path("data/processed/test_chunks.json")
)


loaded_chunks = load_chunks(Path("data/processed/test_chunks.json"))

print(loaded_chunks)
print(loaded_chunks == chunks)