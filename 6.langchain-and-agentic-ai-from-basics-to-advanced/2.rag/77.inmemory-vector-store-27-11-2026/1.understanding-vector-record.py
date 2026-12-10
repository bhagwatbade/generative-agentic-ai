from langchain_core.documents import Document
# STEP 1 — CREATE DOCUMENT
document = Document(
    page_content="Python is a programming language.",
    metadata={
        "source": "python.txt",
        "course": "Python"
    }
)
# STEP 2 — CREATE SAMPLE EMBEDDING
vector = [0.12, -0.35, 0.78]
# STEP 3 — CREATE RECORD
record = {
    "id": "doc_001",
    "text": document.page_content,
    "metadata": document.metadata,
    "embedding": vector
}
# STEP 4 — DISPLAY INFORMATION
print("ID:", record["id"])
print("Text:", record["text"])
print("Metadata:", record["metadata"])
print("Embedding:", record["embedding"])
print("Dimensions:", len(record["embedding"]))