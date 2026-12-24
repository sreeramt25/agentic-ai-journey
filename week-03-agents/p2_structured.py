from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
model = ChatOpenAI(model="gpt-5.6-luna")

class JobPost(BaseModel):
    company : str | None = None
    salary : int | None = None
    is_remote : bool | None = None

Jobpost_reader = model.with_structured_output(JobPost)
result = Jobpost_reader.invoke("Hiring data analyst at Infosys, work from home, salary 30000 per month.")
print(result)
print(type(result))
print(result.salary)