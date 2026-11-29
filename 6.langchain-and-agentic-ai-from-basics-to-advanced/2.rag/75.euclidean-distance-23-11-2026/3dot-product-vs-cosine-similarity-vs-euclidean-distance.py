import math

def dot_product(a, b):
    if len(a) != len(b):
        raise ValueError("Dimensions must match")
    return sum(
        x * y
        for x, y in zip(a, b)
    )

def magnitude(vector):
    return math.sqrt(
        sum(x * x for x in vector)
    )

def cosine_similarity(a, b):
    denominator = magnitude(a) * magnitude(b)
    if denominator == 0:
        raise ValueError("Zero vector not supported")
    return dot_product(a, b) / denominator

def euclidean_distance(a, b):
    if len(a) != len(b):
        raise ValueError("Dimensions must match")
    return math.sqrt(
        sum(
            (x - y) ** 2
            for x, y in zip(a, b)
        )
    )

vector1 = [1, 0]
vector2 = [2, 0]

print("Dot Product:", dot_product(vector1, vector2))

print(
    "Cosine Similarity:",
    cosine_similarity(vector1, vector2)
)

print(
    "Euclidean Distance:",
    euclidean_distance(vector1, vector2)
)