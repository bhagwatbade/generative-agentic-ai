import math
# COSINE SIMILARITY FUNCTION
def cosine_similarity(a, b):
    if len(a) != len(b):
        raise ValueError("Dimensions must match")
    dot_product = sum(
        x * y
        for x, y in zip(a, b)
    )
    magnitude_a = math.sqrt(
        sum(x * x for x in a)
    )
    magnitude_b = math.sqrt(
        sum(y * y for y in b)
    )
    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError("Zero vector not supported")
    return dot_product / (
            magnitude_a * magnitude_b
    )
# SAMPLE VECTOR RECORDS
records = [
    {
        "id": "D1",
        "text": "Artificial Intelligence",
        "embedding": [1.0, 0.0, 0.0]
    },
    {
        "id": "D2",
        "text": "Java Programming",
        "embedding": [0.0, 1.0, 0.0]
    },
    {
        "id": "D3",
        "text": "Machine Learning",
        "embedding": [0.8, 0.6, 0.0]
    }
]
# SAMPLE QUERY VECTOR
query_vector = [1.0, 0.0, 0.0]
# CALCULATE SIMILARITY
results = []
for record in records:
    score = cosine_similarity(
        query_vector,
        record["embedding"]
    )
    results.append({
        "id": record["id"],
        "text": record["text"],
        "score": score
    })
# SORT BY SIMILARITY
results.sort(
    key=lambda item: item["score"],
    reverse=True
)
# PRINT RESULTS
for result in results:
    print(
        result["id"],
        result["text"],
        round(result["score"], 4)
    )
