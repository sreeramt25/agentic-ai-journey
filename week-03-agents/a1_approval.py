from typing import TypedDict
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, END, StateGraph
from langgraph.types import Command, interrupt


class TriageState(TypedDict):
    message: str
    status: str


def ask_human(state: TriageState):
    answer = interrupt(f"{state['message']}\nDelete this message? (yes/no)")

    if answer == "yes":
        return {"status": "deleted"}

    return {"status": "kept"}


builder = StateGraph(TriageState)
builder.add_node("ask_human", ask_human)
builder.add_edge(START, "ask_human")
builder.add_edge("ask_human", END)

graph = builder.compile(checkpointer=InMemorySaver())


config = {"configurable": {"thread_id": "triage-1"}}

result = graph.invoke({"message": "Pay Rs 1500 to join Infosys"}, config=config)   
print(result["__interrupt__"][0].value)                     

answer = input("Your answer: ")                             

result = graph.invoke(Command(resume=answer), config=config)   
print(result["status"])