from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
'''
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
'''
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI

embeddings = GoogleGenerativeAIEmbeddings(
    model=os.getenv("GEMINI_EMBEDDING_MODEL"),
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL"),
    google_api_key=os.getenv("GOOGLE_API_KEY")
)


def course_document(name, category, fee, duration):
    return Document(
        page_content=(
            f"{name} course fee is Rs. {fee}. "
            f"Duration is {duration} days. "
            "Recorded videos are available."
        ),
        metadata={"course": name, "category": category,
                  "fee": fee, "duration": duration}
    )

documents = [
    course_document("Python", "Programming", 3000, 45),
    course_document("Java", "Programming", 5000, 90),
    course_document("LangChain", "AI", 4000, 30),
    course_document("LangGraph", "AI", 4500, 30),
    course_document("Generative AI", "AI", 8000, 60)
]
ids = ["python", "java", "langchain", "langgraph", "genai"]

prompt = ChatPromptTemplate.from_template("""
You are a training institute enquiry assistant.
Answer only using the given context.
If the answer is not available in the context,
say "Information is not available."
Context: {context}
Question: {question}
""")

def ask_ai(vector_store, question):
    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )
    docs = retriever.invoke(question)
    context = "\n".join(doc.page_content for doc in docs)
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"context": context,
                         "question": question})
