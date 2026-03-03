
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI, AzureChatOpenAI
from langchain.prompts import ChatPromptTemplate
from src.config import PROVIDER, CHAT_MODEL
from src.pipeline import build_rag_chain
from src.tools.documentdb_tool import DocumentDBQueryTool
from .state import AgentState

def _llm(temp: float = 0.2):
    return AzureChatOpenAI(model=CHAT_MODEL, temperature=temp) if PROVIDER=="azure" else ChatOpenAI(model=CHAT_MODEL, temperature=temp)

router_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a router for DocuGenie. Decide 'rag' or 'db'. Reply with ONLY one word."),
    ("human", "{question}")
])

def router_node(state: AgentState):
    llm = _llm(0.0)
    out = (router_prompt | llm).invoke({"question": state["question"]})
    route = out.content.strip().lower()
    if route not in ("rag","db"):
        route = "rag"
    state["route"] = route
    return state

rag_chain, retriever = build_rag_chain()

def rag_node(state: AgentState):
    q = state["question"]
    docs = retriever.get_relevant_documents(q)
    citations = [d.metadata.get("source", "doc") for d in docs[:5]]
    answer = rag_chain.invoke({"question": q, "context": docs})
    state["answer"] = answer
    state["evidence"] = citations
    return state

_db_tool = DocumentDBQueryTool()

def db_node(state: AgentState):
    q = state["question"].lower()
    filt = {}
    if "p0" in q: filt["priority"] = "P0"
    if "p1" in q: filt["priority"] = "P1"
    rows = _db_tool._run(collection="tickets", filter=filt or {}, limit=5)
    state["answer"] = str(rows)
    state["evidence"] = ["documentdb:tickets"]
    return state

def finalize_node(state: AgentState):
    return state

def build_graph():
    g = StateGraph(AgentState)
    g.add_node("route", router_node)
    g.add_node("rag", rag_node)
    g.add_node("db", db_node)
    g.add_node("final", finalize_node)
    g.set_entry_point("route")
    g.add_conditional_edges("route", lambda s: s["route"], {"rag": "rag", "db": "db"})
    g.add_edge("rag", "final")
    g.add_edge("db", "final")
    g.add_edge("final", END)
    return g.compile()
