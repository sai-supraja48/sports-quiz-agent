from src.database import load_data, search_facts

load_data()

results = search_facts("World Cup")

print("\nRetrieved Facts:\n")

for fact in results:
    print("-", fact)