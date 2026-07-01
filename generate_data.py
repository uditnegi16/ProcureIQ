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

Invoices require procurement approval.

Late delivery penalty is 2% per delayed week.

The supplier agrees to deliver all contracted goods according to agreed specifications.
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
Document Type: Request For Quotation

RFQ Number: RFQ-{8000+i}

Requested Item: {item}

Required Quantity: {random.randint(50,1000)}

Submission Deadline: 2026-{random.randint(1,12):02d}-15

Purpose:
Collect technical and commercial quotations from qualified suppliers.

Evaluation is based on technical compliance, price and delivery schedule.
""".strip()


def policy(i):
    return f"""
Document Type: Procurement Policy

Policy ID: POL-{200+i}

Competitive bidding is mandatory for procurements above $50000.

A minimum of three supplier quotations must be obtained before vendor selection.

Conflict of interest declarations are mandatory for every procurement committee member.

Purchase orders require procurement approval before invoice processing.

Emergency procurement requires written approval from the Head of Procurement.

Suppliers must comply with all contractual obligations.

Revision {i}
""".strip()