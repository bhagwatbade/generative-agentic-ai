from langchain_chroma import Chroma
from common import documents, ids, embeddings
from common import ask_ai, course_document

vector_store = Chroma(
    collection_name="courses",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)
if not vector_store.get()["ids"]:
    vector_store.add_documents(documents, ids=ids)
    print("New Course Collection Created")
else:
    print("Existing Course Collection Loaded")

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
        results = vector_store.get()
        for content in results["documents"]:
            print(content)

    elif choice == "3":
        fee = int(input("Enter New Fee: "))
        doc = course_document("Python", "Programming", fee, 45)
        if vector_store.get(ids=["python"])["ids"]:
            vector_store.update_document(
                document_id="python", document=doc
            )
            print("Course Updated")
        else:
            print("Python Course Not Found")

    elif choice == "4":
        results = vector_store.similarity_search(
            "AI courses", k=5,
            filter={"$and": [
                {"category": {"$eq": "AI"}},
                {"fee": {"$lt": 5000}}
            ]}
        )
        for doc in results:
            print(doc.page_content)

    elif choice == "5":
        if not vector_store.get(ids=["mcp"])["ids"]:
            doc = course_document("MCP", "AI", 2500, 15)
            vector_store.add_documents([doc], ids=["mcp"])
            print("MCP Course Added")
        else:
            print("Course Already Exists")

    elif choice == "6":
        doc_id = input("Enter Course ID: ")
        if vector_store.get(ids=[doc_id])["ids"]:
            vector_store.delete(ids=[doc_id])
            print("Course Deleted")
        else:
            print("Course Not Found")

    elif choice == "7":
        break