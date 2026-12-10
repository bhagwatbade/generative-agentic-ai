from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
# LOAD CONFIGURATION
load_dotenv()
# CREATE DOCUMENTS
documents = [
    Document(
        page_content="Python is used for automation.",
        metadata={
            "source": "python.txt",
            "course": "Python"
        }
    ),
    Document(
        page_content="Java is used in enterprise software.",
        metadata={
            "source": "java.txt",
            "course": "Java"
        }
    ),
    Document(
        page_content="LangChain helps build AI applications.",
        metadata={
            "source": "langchain.txt",
            "course": "AI"
        }
    )
]
# CREATE EMBEDDING MODEL
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)
# EXTRACT TEXT
texts = [
    document.page_content
    for document in documents
]
# GENERATE EMBEDDINGS
vectors = embeddings.embed_documents(texts)
# VALIDATE RESULTS
if len(documents) != len(vectors):
    raise ValueError("Document/vector count mismatch")

# BUILD RECORDS
records = []
for index, (document, vector) in enumerate(
        zip(documents, vectors),
        start=1
):
    records.append({
        "id": f"doc_{index}",
        "text": document.page_content,
        "metadata": document.metadata.copy(),
        "embedding": vector
    })
# DISPLAY SUMMARY
print("Total Documents:", len(documents))
print("Total Vectors:", len(vectors))
print("Total Records:", len(records))
for record in records:
    print("\nID:", record["id"])
    print("Text:", record["text"])
    print("Metadata:", record["metadata"])
    print(
        "Dimensions:",
        len(record["embedding"])
    )
