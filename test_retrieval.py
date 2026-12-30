from src.retrieval import build_search_engine, search_chunks


chunks = [
    {
        "file_path": "gpu.py",
        "first_character_index": 0,
        "last_character_index": 35,
        "text": "print('GPU memory manager allocates memory')"
    },
    {
        "file_path": "cpu.py",
        "first_character_index": 0,
        "last_character_index": 33,
        "text": "print('CPU scheduler processes requests')"
    },
    {
        "file_path": "memory.py",
        "first_character_index": 0,
        "last_character_index": 32,
        "text": "print('GPU memory usage is monitored')"
    }
]


search_engine = build_search_engine(chunks)
result = search_chunks (
    chunks,
    search_engine,
    query = "banana",
    k = 2
)

print(result)
print("Número de chunks:", len(chunks))
print("Número de resultados:", len(result))

try:
    build_search_engine([])
except ValueError as error:
    print("Error controlado:", error)

try:
    search_chunks(chunks, search_engine, "GPU memory", -1)
except ValueError as error:
    print("Error controlado:", error)

for test_query in ["", "   "]:
    try:
        search_chunks(chunks, search_engine, test_query, 2)
    except ValueError as error:
        print("Error controlado:", error)

try:
    search_chunks(
        chunks[:2],
        search_engine,
        "GPU memory",
        2
    )
except ValueError as error:
    print("Error controlado:", error)