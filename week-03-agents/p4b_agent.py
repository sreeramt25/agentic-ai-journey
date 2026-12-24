from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode


load_dotenv()
model = ChatOpenAI(model="gpt-5.6-luna", reasoning_effort='none')

@tool
def get_email_domain(email:str) -> str:
    """Extract the domain from an email address."""
    return email.split('@')[1]


@tool
def is_free_email(domain: str) -> bool:
    """ Check where the email domain is free to use"""
    return domain in ["gmail.com", "yahoo.com", "outlook.com"]


model = ChatOpenAI(model="gpt-5.6-luna", reasoning_effort="none")
model_with_tools = model.bind_tools([get_email_domain, is_free_email])

def call_model(state : MessagesState):
    print("call_model ran")
    msg = model_with_tools.invoke(state["messages"])
    return {"messages" : [msg]}


def router(state : MessagesState):
    last = state["messages"][-1]
    if last.tool_calls:
        return "tools"
    return END


builder = StateGraph(MessagesState)
builder.add_node("call_model", call_model)
builder.add_node("tools", ToolNode([get_email_domain, is_free_email]))
builder.add_edge(START, "call_model")
builder.add_conditional_edges("call_model", router, ["tools", END])
builder.add_edge("tools","call_model")
agent = builder.compile()

result = agent.invoke({"messages": [HumanMessage("I got a job offer from hr.infosys@gmail.com. Is it from a free email service? Use your tools.")]})

for m in result["messages"]:
    print(type(m).__name__, "|", m.content)