from pydantic import BaseModel

class JobPost(BaseModel):
    company : str | None = None
    salary : int | None = None
    is_remote : bool | None = None

obj = JobPost(company = "Amazon")
print(obj)
print(obj.model_dump())


