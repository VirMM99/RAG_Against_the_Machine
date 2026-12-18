from pathlib import Path
from src.chunking import chunk_markdown, chunk_python

SUPPORTED_EXTENSIONS = {".py", ".md", ".txt"}

IGNORED_DIRECTORIES = {
    ".git",
    "__pycache__",
    ".venv",
    "node_modules",
}


def read_document(file_path: Path) -> str:
    """Read a document and return its text."""
    return file_path.read_text(
        encoding="utf-8",
        errors="replace"
    )


def ingest_file(
        file_path: Path,
        corpus_root: Path,
        max_chunk_size: int = 2000,
) -> list[dict[str, str | int]]:
    """Read a file and split it into chuncks."""
    text = read_document(file_path)

    if file_path.suffix == ".py":
        chunks = chunk_python(text, max_chunk_size)
    else:
        chunks = chunk_markdown(text, max_chunk_size)

    relative_path = file_path.relative_to(corpus_root).as_posix()
    documents = []

    for start, end in chunks:
        documents.append(
            {
                "file_path": relative_path,
                "first_character_index": start,
                "last_character_index": end,
                "text": text[start:end],
            }
        )
    return documents


def ingest_corpus(
    corpus_root: Path,
    max_chunk_size: int = 2000,
) -> list[dict[str, str | int]]:
    """Read all supported documents in a corpus."""
    documents = []

    for file_path in corpus_root.rglob("*"):
        if not file_path.is_file():
            continue
        if any(
            part in IGNORED_DIRECTORIES
            for part in file_path.parts
        ):
            continue
        if file_path.suffix not in SUPPORTED_EXTENSIONS:
            continue

        try:
            file_documents = ingest_file(
                file_path,
                corpus_root,
                max_chunk_size,
            )
            documents.extend(file_documents)
        except (OSError, ValueError) as error:
            print(f"Could not read {file_path}: {error}")
    return documents