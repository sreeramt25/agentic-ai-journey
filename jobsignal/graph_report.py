from typing import TypedDict
from report import retrieve, build_evidence, chain
from langgraph.graph import StateGraph, START, END
import time

class JobState(TypedDict):

    message : str
    results : list
    evidence : str
    report : str
    ids : list

def search_examples(state : JobState):
    print("search_examples ran") 
    return {"results" : retrieve(state["message"])}

def no_evidence_reply(state: JobState):
    print("no_evidence_reply ran") 
    return {"report": "No sufficiently similar examples were found in the library.", "ids":[]}

def write_report(state: JobState):
    print("write_report")
    
    evidence = build_evidence(state["results"])
    start = time.perf_counter()
    msg   = chain.invoke({"message": state["message"], "evidence": evidence})
    elapsed = time.perf_counter() - start
    usage = msg.usage_metadata or {}
    input_tokens = usage.get("input_tokens", 0)
    output_tokens = usage.get("output_tokens", 0)
    ids = [doc.metadata["id"] for doc, dist in state["results"]]
    print(f"[log] seconds={elapsed:.2f} "
        f"input_tokens={input_tokens} "
        f"output_tokens={output_tokens} "
        f"evidence={len(state['results'])}")
    return {"evidence" : evidence, "report" : msg.content, "ids" : ids}

def router(state : JobState):
    if state["results"]:
        return "write_report"
    return "no_evidence_reply"

builder = StateGraph(JobState)
builder.add_node("search_examples", search_examples)
builder.add_node("no_evidence_reply", no_evidence_reply)
builder.add_node("write_report", write_report)
builder.add_edge(START, "search_examples")
builder.add_conditional_edges("search_examples",router, ["no_evidence_reply", "write_report"] )
builder.add_edge("no_evidence_reply", END)
builder.add_edge("write_report", END)

graph = builder.compile()

def investigate(message):
    try:
        result = graph.invoke({"message" : message})
        return result["report"], result["ids"]
    except Exception as e:
        print(f"[error] {type(e).__name__}: {e}")      
        return f"Report could not be generated: {type(e).__name__}", []



if __name__ == "__main__":
    report, ids = investigate("Congratulations! You are selected. Pay Rs 1500 registration fee to confirm your joining.")
    print(report)
    print(ids)
    print(100 * '-')
    report, ids = investigate("Hello, how are you?")
    print(report)
    print(ids)