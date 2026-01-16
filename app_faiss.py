from pymongo import MongoClient
from langchain_core.documents import Document
from dotenv import load_dotenv
import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


load_dotenv()  # reads .env file
MONGO_URI = os.getenv("MONGO_URL")
DB_NAME = os.getenv("MONGO_DB")
COLLECTION_NAME = os.getenv("MONGO_COLLECTION")


def load_mongo_docs():
    client = MongoClient(MONGO_URI)
    collection = client[DB_NAME][COLLECTION_NAME]

    docs = list(collection.find({"runner":"Saint Zac"}, {"_id": 0}))
    print(f"Loaded {len(docs)} records from MongoDB")

    # Convert Mongo docs → LlamaIndex Documents
    li_docs = []
    for d in docs:
        text = (
            f"Runner: {d.get('runner')}\n"
            f"Track: {d.get('track')}\n"
            f"Early Speed: {d.get('earlySpeed')}\n"
            f"Rating: {d.get('rtg')}"
        )

        li_docs.append(
            Document(
                page_content=text,
                metadata={
                    "runner": d.get("runner"),
                    "track": d.get("track"),
                    "earlySpeed": d.get("earlySpeed"),
                    "rtg": d.get("rtg")
                },
            )
        )

    return li_docs

def build_index(documents):
    embeddings = HuggingFaceEmbeddings( model_name="all-MiniLM-L6-v2")
    db=FAISS.from_documents(documents, embeddings)
    #Another way of searching.
    #docs = db.similarity_search("What is the name of the runner?")
    #print("Result is:" + docs[0])
    return db.as_retriever(search_kwargs={"k": 1})

def ask(query_retriever):
    while True:
        q = input("\nType criteria (or type 'exit'): ")
        if q.lower() in ("exit", "quit"):
            break

        response = query_retriever.invoke(q)
        print("\nAnswer:\n", response[0].page_content)


if __name__ == "__main__":
    print("Installed successfully")
    docs = load_mongo_docs()
    query_retriever = build_index(docs)
    print("\nReady — you can now retrieve the document based on criteria!")
    ask(query_retriever)



