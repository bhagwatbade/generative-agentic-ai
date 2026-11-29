#################################################################
import os
from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import GoogleGenerativeAIEmbeddings

embeddings = GoogleGenerativeAIEmbeddings(
    model=os.getenv("GEMINI_EMBEDDING_MODEL"),
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

#################################################################

import math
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

sentence1 = "I want to learn Python."
sentence2 = "How can I study Python programming?"
sentence3 = "The weather is very hot today."

vector1 = embeddings.embed_query(sentence1)
vector2 = embeddings.embed_query(sentence2)
vector3 = embeddings.embed_query(sentence3)

score1 = cosine_similarity(
    vector1,
    vector2
)

score2 = cosine_similarity(
    vector1,
    vector3
)

print("Sentence 1:", sentence1)
print("\nSentence 2:", sentence2)
print("Similarity:", round(score1, 4))
print("\nSentence 3:", sentence3)
print("Similarity:", round(score2, 4))