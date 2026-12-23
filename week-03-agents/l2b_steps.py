from typing import TypedDict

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


state: JobState = {"message": "Hello, how are you?", "evidence": [], "report": ""}

update1 = search(state)
print(update1)
print(type(update1))
state.update(update1)
print(state)

update2 = write_report(state)
print(update2)
print(type(update2))
state.update(update2)
print(state)
