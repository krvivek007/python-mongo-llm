from pymongo import MongoClient
from llama_index.core import VectorStoreIndex, Document
from dotenv import load_dotenv
import os
from langchain_huggingface import HuggingFaceEmbeddings


load_dotenv()  # reads .env file
os.environ["HF_API_KEY"] = os.getenv("HF_API_KEY")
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
                text=text,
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
    index = VectorStoreIndex.from_documents(documents, embeddings=embeddings)
    return index.as_query_engine()

def ask(query_engine):
    while True:
        q = input("\nAsk a question (or type 'exit'): ")
        if q.lower() in ("exit", "quit"):
            break

        response = query_engine.query(q)
        print("\nAnswer:\n", response)


if __name__ == "__main__":
    print("Installed successfully")
    docs = load_mongo_docs()
    query_engine = build_index(docs)

    print("\nReady — you can now ask natural-language questions!")
    ask(query_engine)



