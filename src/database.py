import json
import os
import chromadb
from chromadb.utils import embedding_functions

# Create persistent ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Default embedding model
embedding_function = embedding_functions.DefaultEmbeddingFunction()

# Create or get collection
collection = client.get_or_create_collection(
    name="cricket_collection",
    embedding_function=embedding_function
)


def load_data():
    """Load cricket facts into ChromaDB (only once)."""

    if collection.count() > 0:
        print("Database already contains data.")
        return

    with open("data/sports_facts.json", "r") as file:
        facts = json.load(file)

    documents = []
    metadatas = []
    ids = []

    for i, item in enumerate(facts):
        documents.append(item["fact"])
        metadatas.append({"sport": item["sport"]})
        ids.append(str(i))

    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )

    print("Cricket facts added successfully.")


def search_facts(query):
    """Retrieve relevant cricket facts."""

    results = collection.query(
        query_texts=[query],
        n_results=3
    )

    return results["documents"][0]