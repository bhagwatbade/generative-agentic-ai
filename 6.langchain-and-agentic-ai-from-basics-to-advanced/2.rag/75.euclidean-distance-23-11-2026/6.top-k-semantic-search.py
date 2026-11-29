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

documents = [
    "Python is a programming language.",
    "Employees can work remotely.",
    "The library closes at 6 PM.",
    "Staff members can perform their jobs from home.",
    "Students can attend online training."
]

question = "Can employees work from home?"

document_vectors = embeddings.embed_documents(
    documents
)

query_vector = embeddings.embed_query(
    question
)

results = []
for document, vector in zip(
        documents,
        document_vectors
):
    score = cosine_similarity(
        query_vector,
        vector
    )
    results.append({
        "document": document,
        "score": score
    })

ranked_results = sorted(
    results,
    key=lambda item: item["score"],
    reverse=True
)

print("Question:", question)
print("\nRANKED DOCUMENTS")
for rank, result in enumerate(
        ranked_results,
        start=1
):
    print(f"\nRank {rank}")
    print("Document:", result["document"])
    print(
        "Similarity:",
        round(result["score"], 4)
    )

top_k = 3
top_results = ranked_results[:top_k]
print("\nTOP", top_k, "RESULTS")
for rank, result in enumerate(
        top_results,
        start=1
):
    print(f"\nRank {rank}")
    print("Document:", result["document"])
    print(
        "Similarity:",
        round(result["score"], 4)
    )
