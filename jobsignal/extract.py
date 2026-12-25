from typing import Literal
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


load_dotenv()
model = ChatOpenAI(model="gpt-5.6-luna")


class JobDetails(BaseModel):
    company : str | None = Field(default= None, description= "Company named in the message. None if not mentioned.")
    contact_email : str | None = Field(default= None, description= "email mentioned in the message. None if not mentioned")
    payment_requested : bool | None = Field(default= None, description= "Any Payment requested for Joining the Company. None if not mentioned")
    fee_amount : int | None = Field(default= None, description= "Any Amount requested for Joining the Company. None if not mentioned")
    channel : Literal["Job portal posting", "Instagram DM", 
            "SMS", "Naukri message", "LinkedIn message", "Email", 
            "WhatsApp", "Telegram"] | None = Field(default= None, description= "Identify only the platform through which the job message was originally" \
            " received. A platform mentioned as a contact method, such as Telegram or WhatsApp, " \
            "does not establish the original channel. If the original channel is not explicitly " \
            "stated,use the schema's unknown or missing-value option. ")

details_reader = model.with_structured_output(JobDetails)

if __name__ == "__main__":
    result = details_reader.invoke("Dear candidate, you are selected at Infosys. Pay Rs 1500 as registration fee. Contact hr.infosys@gmail.com")
    print(result)