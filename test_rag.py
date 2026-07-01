from rag_pipeline import query_rag

result = query_rag(
    "What is the bidding requirement above $50000?"
)

print("\nANSWER:\n")
print(result["answer"])

print("\nSOURCES:\n")
for s in result["sources"]:
    print("-", s)