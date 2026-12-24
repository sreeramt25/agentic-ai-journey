from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage


load_dotenv()
model = ChatOpenAI(model="gpt-5.6-luna", reasoning_effort='none')

@tool
def get_email_domain(email:str) -> str:
    """Extract the domain from an email address."""
    return email.split('@')[1]

messages = [HumanMessage("I got a job offer from hr.infosys@gmail.com. Is this Infosys's own email domain?")]
model_with_tool = model.bind_tools([get_email_domain])
msg = model_with_tool.invoke(messages) #tool call
messages.append(msg)  #now messages has tool call
#print(msg.tool_calls[0])
tool_msg = get_email_domain.invoke(msg.tool_calls[0])
#print(tool_msg)
messages.append(tool_msg)
final = model_with_tool.invoke(messages)
print(final.content)
print(len(messages))