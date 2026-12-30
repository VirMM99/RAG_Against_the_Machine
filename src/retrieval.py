from rank_bm25 import BM25Okapi


def tokenize(text: str) -> list[str]:
    """Convert text into lowercase tokens and split the text"""
    tokens = text.lower().split()
    return tokens

def build_search_engine(chunks: list[dict[str, str | int]]) -> BM25Okapi:
    """Build a BM25 search index"""
    if not chunks:
        raise ValueError("Cannot build a BM25 index without documents")
    token_storage = []
    for chunk in chunks:
        text = chunk["text"]
        tokens = tokenize(text)
        token_storage.append(tokens)
    token_index = BM25Okapi(token_storage)
    # Create the BM25 index
    return token_index


def search_chunks(chunks: list[dict[str, str | int]], search_engine: BM25Okapi, query: str, k: int) -> list[dict[str, str | int]]:
    if k <= 0:
        raise ValueError("K must be greater than 0")
    if not query.strip():
        raise ValueError("Query cannot be empty")
    # Covert the question in tokens
    query_tokens = tokenize(query)

    # Calculate all chunks scores
    scores = search_engine.get_scores(query_tokens)

    if len(scores) != len(chunks):
        raise ValueError("The BM25 index and chunks have different sizes")
    if all(score == 0 for score in scores):
        return []
    # Sort the indices by their scores
    ordered_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )

    # Stay with the best k
    top_indices = ordered_indices[:k]

    # Relate the indices
    # that the ranking returns to us
    # with the original fragments.
    top_chunks = []
    for top in top_indices:
        top_chunks.append(chunks[top])

    return top_chunks

