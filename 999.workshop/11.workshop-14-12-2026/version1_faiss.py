from pathlib import Path
from langchain_community.vectorstores import FAISS
from common import documents, ids, embeddings
from common import ask_ai, course_document

DB_PATH = "faiss_db"
if Path(DB_PATH, "index.faiss").exists():
    vector_store = FAISS.load_local(
        DB_PATH, embeddings,
        allow_dangerous_deserialization=True
    )
    print("Existing FAISS database loaded")
else:
    vector_store = FAISS.from_documents(
        documents, embeddings, ids=ids
    )
    vector_store.save_local(DB_PATH)
    print("New FAISS database created")

while True:
    print("\n--- COURSE ASSISTANT ---")
    print("1. Ask Question")
    print("2. Display All Courses")
    print("3. Update Python Course Fee")
    print("4. Search AI Courses Below Rs. 5000")
    print("5. Add New Course")
    print("6. Delete Course")
    print("7. Exit")
    choice = input("Enter Choice: ")

    if choice == "1":
        question = input("Ask Question: ")
        print(ask_ai(vector_store, question))
    elif choice == "2":
        for doc_id in vector_store.index_to_docstore_id.values():
            doc = vector_store.docstore.search(doc_id)
            print(doc.page_content)

    elif choice == "3":
        fee = int(input("Enter New Fee: "))
        doc = course_document("Python", "Programming", fee, 45)
        if "python" in vector_store.index_to_docstore_id.values():
            vector_store.delete(ids=["python"])
            vector_store.add_documents([doc], ids=["python"])
            vector_store.save_local(DB_PATH)
            print("Course Updated")
        else:
            print("Python Course Not Found")

    elif choice == "4":
        results = vector_store.similarity_search(
            "AI courses", k=5,
            fetch_k=100,
            filter={"$and": [
                {"category": {"$eq": "AI"}},
                {"fee": {"$lt": 5000}}
            ]}
        )
        for doc in results:
            print(doc.page_content)

    elif choice == "5":
        if "mcp" not in vector_store.index_to_docstore_id.values():
            doc = course_document("MCP", "AI", 2500, 15)
            vector_store.add_documents([doc], ids=["mcp"])
            vector_store.save_local(DB_PATH)
            print("MCP Course Added")
        else:
            print("Course Already Exists")

    elif choice == "6":
        doc_id = input("Enter Course ID: ")
        if doc_id in vector_store.index_to_docstore_id.values():
            vector_store.delete(ids=[doc_id])
            vector_store.save_local(DB_PATH)
            print("Course Deleted")
        else:
            print("Course Not Found")

    elif choice == "7":
        break
