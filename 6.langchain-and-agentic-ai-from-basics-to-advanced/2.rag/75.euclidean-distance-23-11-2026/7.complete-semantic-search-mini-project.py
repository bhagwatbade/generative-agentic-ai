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

from langchain_core.documents import Document

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_openai import OpenAIEmbeddings
# STEP 1 — LOAD ENVIRONMENT VARIABLES

#load_dotenv()

# STEP 2 — CREATE KNOWLEDGE BASE
documents = [
    Document(
        page_content=(
            "DURGASOFT provides Python training "
            "for beginners and experienced developers."
        ),
        metadata={
            "source": "python_course.txt",
            "category": "Courses"
        }
    ),
    Document(
        page_content=(
            "Java training covers object-oriented "
            "programming and enterprise development."
        ),
        metadata={
            "source": "java_course.txt",
            "category": "Courses"
        }
    ),
    Document(
        page_content=(
            "Students can attend live online classes "
            "from their homes using the internet."
        ),
        metadata={
            "source": "online_classes.txt",
            "category": "Learning"
        }
    ),
    Document(
        page_content=(
            "Registered students can access "
            "recorded sessions according to "
            "their course access conditions."
        ),
        metadata={
            "source": "recordings.txt",
            "category": "Learning"
        }
    ),
    Document(
        page_content=(
            "Students can contact the support "
            "team for course fee information."
        ),
        metadata={
            "source": "fees.txt",
            "category": "Support"
        }
    ),
    Document(
        page_content=(
            "The student support team helps "
            "with course access and technical issues."
        ),
        metadata={
            "source": "support.txt",
            "category": "Support"
        }
    )
]

# STEP 3 — SPLIT DOCUMENTS
splitter = RecursiveCharacterTextSplitter(
    chunk_size=150,
    chunk_overlap=20
)
chunks = splitter.split_documents(documents)

# STEP 4 — CREATE EMBEDDING MODEL
'''
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)
'''

# STEP 5 — GENERATE DOCUMENT EMBEDDINGS
chunk_texts = [
    chunk.page_content
    for chunk in chunks
]
document_vectors = embeddings.embed_documents(
    chunk_texts
)

# STEP 6 — COSINE SIMILARITY FUNCTION
def cosine_similarity(a, b):
    if len(a) != len(b):
        raise ValueError(
            "Vector dimensions must match"
        )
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
        raise ValueError(
            "Cosine similarity requires non-zero vectors"
        )
    return dot_product / (
            magnitude_a * magnitude_b
    )

# STEP 7 — SEMANTIC SEARCH FUNCTION
def semantic_search(question, top_k=3):
    query_vector = embeddings.embed_query(
        question
    )
    results = []
    for index, (chunk, vector) in enumerate(
            zip(chunks, document_vectors),
            start=1
    ):
        score = cosine_similarity(
            query_vector,
            vector
        )
        results.append({
            "chunk_id": index,
            "text": chunk.page_content,
            "metadata": chunk.metadata,
            "score": score
        })
    ranked_results = sorted(
        results,
        key=lambda item: item["score"],
        reverse=True
    )
    return ranked_results[:top_k]

# STEP 8 — ACCEPT USER QUESTION
question = input(
    "Enter your question: "
).strip()

if not question:
    raise ValueError(
        "Question cannot be empty"
    )

# STEP 9 — SEARCH DOCUMENTS
results = semantic_search(
    question,
    top_k=3
)

# STEP 10 — DISPLAY RESULTS
print("\nQUESTION:")
print(question)
print("\nTOP MATCHING DOCUMENTS:")
for rank, result in enumerate(
        results,
        start=1
):
    print(f"\nRank {rank}")
    print(
        "Similarity:",
        round(result["score"], 4)
    )
    print(
        "Text:",
        result["text"]
    )
    print(
        "Source:",
        result["metadata"].get("source")
    )
    print(
        "Category:",
        result["metadata"].get("category")
    )