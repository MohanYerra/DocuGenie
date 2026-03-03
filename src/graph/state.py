
from typing import List, Dict, Any, TypedDict
class AgentState(TypedDict):
    question: str
    context: str
    evidence: List[str]
    route: str  # 'rag' | 'db'
    answer: str
