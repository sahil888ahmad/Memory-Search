from query import search, ask

print("--- SEARCH RESULTS ---")
results = search("iran israel war")
for r in results:
    print(f"Score: {r['relevance']} | Source: {r['source']} | Text: {r['text'][:50]}...")

print("\n--- FULL ANSWER ---")
result = ask("tell me about the war between iran vs israel.")
print(result['answer'])
