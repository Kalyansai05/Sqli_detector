# src/create_dataset.py
"""
Run from project root:
python -m src.create_dataset
This will write data/sqli_data.csv
"""
import csv
import random
import os

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
OUT = os.path.join(OUT_DIR, "sqli_data.csv")
os.makedirs(OUT_DIR, exist_ok=True)

malicious_base = [
    "' OR 1=1 --",
    "admin' OR '1'='1",
    "Robert'); DROP TABLE users; --",
    "1' AND SLEEP(5) --",
    "'; EXEC xp_cmdshell('dir'); --",
    "\" UNION SELECT username, password FROM users --",
    "'); DELETE FROM accounts; --",
    "' OR '1'='1' /*",
    "' UNION ALL SELECT NULL--",
    "1; DROP TABLE students",
    "'; WAITFOR DELAY '0:0:5'--",
    "' OR EXISTS(SELECT * FROM users) --",
    "' OR 'x'='x",
    "admin'--",
    "' OR 'a'='a"
]

benign_base = [
    "john", "alice", "bob_smith", "hello123", "kalyan",
    "email@example.com", "product123", "search term", "contact@domain.com",
    "order=1234", "page=1", "user_42", "sessionid=abc123", "profile", "settings"
]

rows = []

# Expand malicious samples
for i in range(600):
    base = random.choice(malicious_base)
    suffix = ""
    if random.random() < 0.4:
        suffix = str(random.randint(0, 999))
    prefix = "'" * random.randint(0,1) if random.random() < 0.2 else ""
    sample = f"{prefix}{base}{suffix}"
    rows.append((sample, "malicious"))

# Expand benign samples
for i in range(1200):
    base = random.choice(benign_base)
    if random.random() < 0.6:
        sample = f"{base}{random.randint(0,9999)}"
    else:
        sample = base
    rows.append((sample, "benign"))

random.shuffle(rows)

with open(OUT, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["text", "label"])
    for t, l in rows:
        writer.writerow([t, l])

print(f"Wrote {len(rows)} rows to {OUT}")
