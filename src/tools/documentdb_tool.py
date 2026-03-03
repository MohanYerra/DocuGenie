
from typing import Dict, Any
from pymongo import MongoClient
from pydantic import BaseModel, Field
from langchain.tools import BaseTool
from src.config import DOCUMENTDB_URI, DOCUMENTDB_DB

class TicketQueryInput(BaseModel):
    collection: str = Field(..., description="Collection name, e.g., tickets")
    filter: Dict[str, Any] = Field(default_factory=dict, description="Mongo-style filter")
    limit: int = 5

class DocumentDBQueryTool(BaseTool):
    name = "documentdb_query"
    description = (
        "Query Amazon DocumentDB (MongoDB-compatible). "
        "Useful for fetching live structured data like tickets, incidents, customers."
    )
    args_schema = TicketQueryInput

    def _run(self, collection: str, filter: dict = None, limit: int = 5):
        if not DOCUMENTDB_URI:
            return "DOCUMENTDB_URI not configured."
        client = MongoClient(DOCUMENTDB_URI, tls=True)
        db = client[DOCUMENTDB_DB]
        cur = db[collection].find(filter or {}).limit(limit)
        rows = list(cur)
        for r in rows:
            r.pop("_id", None)
        return rows

    async def _arun(self, *args, **kwargs):
        raise NotImplementedError
