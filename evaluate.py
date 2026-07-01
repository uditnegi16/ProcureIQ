from rag_pipeline import query_rag

tests = [
    ("What is the bidding requirement above $50000?", ["competitive bidding"]),
    ("How many supplier quotations are required?", ["three"]),
    ("What is the late delivery penalty?", ["2%"]),
    ("What payment terms are used?", ["net"]),
    ("Which delivery terms are mentioned?", ["FOB", "CIF", "Delivered"]),
    ("What is the purpose of an RFQ?", ["technical", "commercial"]),
    ("What information is in a purchase order?", ["quantity"]),
    ("Who supplies laptops?", ["laptops"]),
    ("What is required before invoice approval?", ["procurement approval"]),
    ("What document contains supplier agreements?", ["contract"]),
    ("What is the contract value?", ["$"]),
    ("Which city receives deliveries?", ["Delhi", "Mumbai", "Pune"]),
    ("What is the requested quantity in RFQs?", ["quantity"]),
    ("What are procurement policies?", ["policy"]),
    ("What item is requested in RFQs?", ["item"]),
    ("What is the contract end date?", ["2027"]),
    ("What is the PO number format?", ["PO-"]),
    ("What is the RFQ number format?", ["RFQ-"]),
    ("Who approves purchase orders?", ["procurement"]),
    ("Is conflict of interest declaration mandatory?", ["conflict"]),
]

passed = 0

print("=" * 60)
print("ProcureIQ Evaluation")
print("=" * 60)

for question, keywords in tests:
    result = query_rag(question)
    answer = result["answer"].lower()

    if any(k.lower() in answer for k in keywords):
        passed += 1
        status = "PASS"
    else:
        status = "FAIL"

    print(f"{status:5} | {question}")

coverage = passed / len(tests) * 100

print("\n" + "=" * 60)
print(f"Tests Passed : {passed}/{len(tests)}")
print(f"Retrieval Coverage : {coverage:.2f}%")
print("=" * 60)