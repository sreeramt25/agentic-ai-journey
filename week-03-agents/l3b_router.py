from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class JobState(TypedDict):
    message: str
    evidence: list
    report: str

def search(state: JobState):
    if "fee" in state["message"]:
        return {"evidence": ["Real scam post: pay Rs 2000 registration fee"]}
    return {"evidence": []}

def write_report(state: JobState):
    return {"report" : f"Report based on {len(state["evidence"])} example"}
    
def no_evidence_reply(state: JobState):
    return {"report": "No evidence found"}

def choose_path(state : JobState):
    if state["evidence"]:
        return "write_report"
    return "no_evidence_reply"

builder = StateGraph(JobState)
builder.add_node("search", search)
builder.add_node("write_report", write_report)
builder.add_node("no_evidence_reply", no_evidence_reply)
builder.add_edge(START, "search")
builder.add_conditional_edges("search",choose_path,["write_report", "no_evidence_reply"])
builder.add_edge("write_report",END)
builder.add_edge("no_evidence_reply",END)
graph = builder.compile()

result1 = graph.invoke({"message": "Pay a fee to get the job", "evidence": [], "report": ""})
result2 = graph.invoke({"message": "Give bank details to get  the job", "evidence": [], "report": ""})
print(result1)
print((result2))