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
    if state["evidence"]:
        return {"report" : f"Report based on {len(state["evidence"])} example"}
    return {"report": "No evidence found"}

builder = StateGraph(JobState)
builder.add_node("search",search)
builder.add_node("write_report",write_report)
builder.add_edge(START, "search")
builder.add_edge("search","write_report")
builder.add_edge("write_report",END)
graph = builder.compile()

result = graph.invoke({"message": "Pay a fee to get the job", "evidence": [], "report": ""})
print(result)
print(type(result))