import math
vector1 = [1, 0]
vector2 = [0.8, 0.6]

dot_product = sum(
    x * y
    for x, y in zip(vector1, vector2)
)

magnitude1 = math.sqrt(
    sum(x * x for x in vector1)
)

magnitude2 = math.sqrt(
    sum(y * y for y in vector2)
)

similarity = dot_product / (
        magnitude1 * magnitude2
)

print("Vector 1:", vector1)
print("Vector 2:", vector2)
print("Dot Product:", dot_product)
print("Magnitude 1:", magnitude1)
print("Magnitude 2:", magnitude2)
print("Cosine Similarity:", round(similarity, 4))