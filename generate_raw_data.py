import pandas as pd

def create_raw_expenses(output_path="expenses.csv"):
    rows = [
        {"transaction_id": "TXN-1001", "date": "2026-11-02", "category": "Supplies", "description": "Chart paper and markers", "amount": "240.50"},
        {"transaction_id": "TXN-1002", "date": "2026-11-03", "category": "Refreshments", "description": "Tea and biscuits for committee meet", "amount": "300.00"},
        {"transaction_id": "TXN-1003", "date": "2026-11-05", "category": "Events", "description": "Auditorium mic battery pack", "amount": "180.00"},
        {"transaction_id": "TXN-1004", "date": "2026-11-06", "category": "Supplies", "description": "Printer ink cartridge", "amount": "650.00"},
        {"transaction_id": "TXN-1004", "date": "2026-11-06", "category": "Supplies", "description": "Printer ink cartridge", "amount": "650.00"},
        {"transaction_id": "TXN-1005", "date": "2026-11-08", "category": "Events", "description": "Guest speaker memento", "amount": " 450.00 "},
        {"transaction_id": "TXN-1006", "date": "2026-11-10", "category": "Refreshments", "description": "Samosas for workshop volunteers", "amount": "520.00"},
        {"transaction_id": "TXN-1007", "date": "2026-11-11", "category": "Supplies", "description": "Lanyards and badge holders", "amount": ""},
        {"transaction_id": "TXN-1008", "date": "2026-11-12", "category": "Events", "description": "Stage backdrop banner print", "amount": "1200.00"},
        {"transaction_id": "TXN-1009", "date": "2026-11-14", "category": "Refreshments", "description": "Water bottles for coding sprint", "amount": "300.00"},
        {"transaction_id": "TXN-1010", "date": "2026-11-15", "category": "Supplies", "description": "Notepads and pens", "amount": "195.00"},
        {"transaction_id": "TXN-1011", "date": "2026-11-17", "category": "Events", "description": "Poster board stand rental", "amount": "350.00"},
        {"transaction_id": "TXN-1012", "date": "2026-11-18", "category": "Refreshments", "description": "Coffee flasks for judges", "amount": "410.00"},
        {"transaction_id": "TXN-1013", "date": "2026-11-20", "category": "Supplies", "description": "Extension cord and tape", "amount": "275.50"},
    ]
    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False)
    print(f"Saved {len(df)} raw records to {output_path}")

if __name__ == "__main__":
    create_raw_expenses()
