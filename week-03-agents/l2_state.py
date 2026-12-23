from typing import TypedDict

class Jobstate(TypedDict):
    message : str
    evidence : list
    report : str

state : Jobstate = {"message" : "Congartulations ! You are Selected for this  Position", "evidence" : [], "report" : ""}

state["evidence"] = ["Pay ₹500 registration fee to get this job"]

print(state)
print(state["evidence"])
print(Jobstate.__annotations__)