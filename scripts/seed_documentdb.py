
import json, os
from pymongo import MongoClient

uri = os.environ.get("DOCUMENTDB_URI")
dbname = os.environ.get("DOCUMENTDB_DB", "enterprise")
if not uri:
    print("Set DOCUMENTDB_URI env var.")
    raise SystemExit(1)

client = MongoClient(uri, tls=True)
db = client[dbname]

with open("data/sample_documentdb/tickets.json", "r", encoding="utf-8") as f:
    docs = json.load(f)
db["tickets"].insert_many(docs)
print(f"Inserted {len(docs)} tickets into {dbname}.tickets")
