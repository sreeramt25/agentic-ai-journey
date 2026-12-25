from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
model = ChatOpenAI(model="gpt-5.6-luna")

class JobPost(BaseModel):
    company : str | None = None
    salary : int | None = Field(default= None, description= "Salary per month for this job. None if not mentioned." )
    is_remote : bool | None = None
    fee_asked :int | None = Field(default= None, description= "Fee asked  for joining the company")

Jobpost_reader = model.with_structured_output(JobPost)
result = Jobpost_reader.invoke("Congratulations! You are selected. Pay Rs 1500 registration fee to confirm your joining.")
print(result)
