"""We don't need imports"""

def _split_text(
    text: str,
    max_chunk_size: int,
    separators: tuple[str, ...],
) -> list[tuple[int, int]]:
    """Split text into ranges without exceeding the maximus size."""
    if max_chunk_size <= 0:
        raise ValueError("max_chunk_size must be greater than 0")

    ranges: list[tuple[int, int]] = []
    start = 0

    while start < len(text):
        hard_limit = min(start + max_chunk_size, len(text))
        end = hard_limit

        if hard_limit < len(text):
            min_boundary = start + max_chunk_size // 2

            for separator in separators:
                position = text.rfind(
                    separator,
                    min_boundary,
                    hard_limit,
                )
                if position != -1:
                    end = position + len(separator)
                    break
        if end <= start:
            end = hard_limit

        ranges.append((start, end))
        start = end
    return ranges


def chunk_python(
        text: str,
        max_chunk_size: int = 2000,
) -> list[tuple[int, int]]:
    """Split Python code, preferring blank lines and line boundaries.
    This tells split_text where to cut"""
    return _split_text(
        text,
        max_chunk_size,
        ("\n\n", "\n"),
    )


def chunk_markdown(
    text: str,
    max_chunk_size: int = 2000,
) -> list[tuple[int, int]]:
    """Split Markdown/text, preferring headings and paragraphs.
    This tells split_text where to cut"""
    return _split_text(
        text, max_chunk_size, 
        ("\n# ", "\n\n", "\n"),
    )
