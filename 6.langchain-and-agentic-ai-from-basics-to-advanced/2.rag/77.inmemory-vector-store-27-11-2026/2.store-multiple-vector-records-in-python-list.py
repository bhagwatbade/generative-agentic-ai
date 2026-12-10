from langchain_core.documents import Document
# CREATE DOCUMENTS
documents = [
    Document(
        page_content="Python is used for automation.",
        metadata={"course": "Python"}
    ),
    Document(
        page_content="Java is used in enterprise apps.",
        metadata={"course": "Java"}
    ),
    Document(
        page_content="LangChain helps build AI apps.",
        metadata={"course": "AI"}
    )
]
# SAMPLE VECTORS
vectors = [
    [0.1, 0.2, 0.3],
    [0.4, 0.5, 0.6],
    [0.7, 0.8, 0.9]
]
# CREATE RECORDS
records = []
for index, (document, vector) in enumerate(
        zip(documents, vectors),
        start=1
):
    record = {
        "id": f"doc_{index}",
        "text": document.page_content,
        "metadata": document.metadata,
        "embedding": vector
    }
    records.append(record)
# DISPLAY RECORDS
print("Total Records:", len(records))
for record in records:
    print("\nID:", record["id"])
    print("Text:", record["text"])
    print("Metadata:", record["metadata"])
    print("Dimensions:", len(record["embedding"]))