
                from fastapi import FastAPI
                from pydantic import BaseModel
                from src.graph.build import build_graph

                app = FastAPI()
                workflow = build_graph()

                class ChatReq(BaseModel):
                    message: str

                @app.get("/healthz")
                def healthz():
                    return {"ok": True}

                @app.post("/chat")
                def chat(req: ChatReq):
                    state = workflow.invoke({"question": req.message, "context": "", "evidence": [], "route": "", "answer": ""})
                    output = state.get("answer")
                    if isinstance(output, dict) and "output_text" in output:
                        output = output["output_text"]
                    citations = state.get("evidence", [])
                    if citations:
                        output = f"{output}

Citations: " + ", ".join(citations)
                    return {"output": output}
