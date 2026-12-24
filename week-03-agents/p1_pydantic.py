from pydantic import BaseModel

class JobPost(BaseModel):
    company : str
    salary : int
    is_remote : bool

obj = JobPost(company = "Amazon", salary = 1800000, is_remote =False)
print(obj)
print(obj.company)

wrong = JobPost(company = "Amazon", salary = "not mentioned", is_remote =False)
print(wrong)