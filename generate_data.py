import random
from pathlib import Path

random.seed(42)

OUTPUT_DIR = Path("data/documents")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

suppliers = [
    "ABC Industries",
    "Vertex Supplies",
    "NovaTech",
    "Global Components",
    "Prime Logistics",
    "Skyline Manufacturing",
    "BluePeak Solutions",
    "Orion Systems",
    "Pinnacle Metals",
    "Zenith Traders",
]

items = [
    "Laptops",
    "Steel Sheets",
    "Office Chairs",
    "Network Switches",
    "Safety Helmets",
    "Printer Toner",
    "Industrial Valves",
    "Servers",
    "Packaging Material",
    "CCTV Cameras",
]

cities = [
    "Delhi",
    "Mumbai",
    "Bengaluru",
    "Pune",
    "Hyderabad",
    "Chennai",
]

payment_terms = [
    "Net 30",
    "Net 45",
    "Net 60",
]

delivery_terms = [
    "FOB Origin",
    "Delivered Duty Paid",
    "CIF",
]


def contract(i):
    supplier = random.choice(suppliers)
    item = random.choice(items)

    return f"""
Document Type: Supplier Contract
Contract ID: CNT-{1000+i}
Supplier: {supplier}
Item: {item}
Contract Value: ${random.randint(10000,500000)}
Start Date: 2025-{random.randint(1,12):02d}-01
End Date: 2027-{random.randint(1,12):02d}-28
Payment Terms: {random.choice(payment_terms)}
Delivery Terms: {random.choice(delivery_terms)}

The supplier agrees to provide {item}.
Late delivery penalty is 2% per delayed week.
Invoices require procurement approval.
""".strip()


def po(i):
    supplier = random.choice(suppliers)
    item = random.choice(items)

    return f"""
Document Type: Purchase Order
PO Number: PO-{5000+i}
Supplier: {supplier}
Item: {item}
Quantity: {random.randint(10,500)}
Unit Price: ${random.randint(50,3000)}
Delivery City: {random.choice(cities)}

Purchase order approved by Procurement Department.
""".strip()


def rfq(i):
    item = random.choice(items)

    return f"""
Document Type: RFQ
RFQ Number: RFQ-{8000+i}
Requested Item: {item}
Required Quantity: {random.randint(50,1000)}
Submission Deadline: 2026-{random.randint(1,12):02d}-15

Suppliers should submit technical and commercial proposals.
""".strip()


def policy(i):
    return f"""
Document Type: Procurement Policy

Policy ID: POL-{200+i}

Competitive bidding is mandatory above $50000.

Minimum three supplier quotations are required.

Conflict of interest declarations are mandatory.

Revision {i}
""".strip()


for i in range(200):
    (OUTPUT_DIR / f"contract_{i+1}.txt").write_text(contract(i), encoding="utf-8")

for i in range(150):
    (OUTPUT_DIR / f"purchase_order_{i+1}.txt").write_text(po(i), encoding="utf-8")

for i in range(150):
    (OUTPUT_DIR / f"rfq_{i+1}.txt").write_text(rfq(i), encoding="utf-8")

for i in range(100):
    (OUTPUT_DIR / f"policy_{i+1}.txt").write_text(policy(i), encoding="utf-8")

print(f"Generated {len(list(OUTPUT_DIR.glob('*.txt')))} documents.")