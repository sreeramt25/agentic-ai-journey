from langchain_core.tools import tool
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


load_dotenv()
model = ChatOpenAI(model="gpt-5.6-luna", reasoning_effort='none')

@tool
def get_email_domain(email:str) -> str:
    """Extract the domain from an email address."""
    return email.split('@')[1]



model_with_tools = model.bind_tools([get_email_domain])
msg1 = model_with_tools.invoke("Which domain is hr.infosys@gmail.com from?")

print(msg1.content)
print(msg1.tool_calls)
call1 = msg1.tool_calls[0]
result  = get_email_domain.invoke(call1["args"])
print(result)

msg2 = model_with_tools.invoke("Hello, how are you?")
print(msg2.tool_calls)
