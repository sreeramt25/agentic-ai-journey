from report import retrieve, build_evidence
from typing import Literal
from pydantic import BaseModel, Field
from langchain_core.tools import tool
from sqlalchemy import text
import pandas as pd
from db import engine
from typing import Literal



@tool
def search_similar_posts(message: str) -> str:
    """
    Search for posts similar to the given message.

    Returns a warning if no similar posts are found.
    No matches do not mean the message is safe.
    """
    results = retrieve(message)
    if not results:
        return "No similar posts were found. This does not mean the message is safe."
    return build_evidence(results)


ScamType = Literal["fraudulent_posting", "fake_offer_letter", "task_scam", "mlm_recruitment",
        "money_mule", "overseas_job", "upfront_fee", "identity_theft",
        "govt_job_scam", "fake_placement_agency", "data_entry_wfh"]
@tool
def scam_type_stats(scam_type: ScamType) -> str:
    """Count job postings for a specific scam type in the jobs_library dataset."""

    query = text("SELECT count( scam_type) FROM jobs_library where scam_type =:scam_type")
    df = pd.read_sql(query,engine, params= {"scam_type": scam_type})
    count = df.iloc[0,0]
    if count == 0:
        return  f"No jobs found for scam type: {scam_type}"
    return f"Found {count} jobs for scam type: {scam_type}. Note: Most of the dataset is synthetic."

@tool
def check_email(email : str) -> str:
    """Check if an email address uses a free service, which is a warning sign. It can't prove the email is real."""   
    if '@' not in email:
        return "it isn't a valid email address"
    domain = email.split('@')[1].lower()
    if domain in ["gmail.com", "yahoo.com", "outlook.com"]:
        return "it's a free service, which is a warning sign, not proof of a scam"
    return f"Check that this domain : {domain} belongs to that company "


if __name__ == "__main__":

    #print(search_similar_posts.invoke({"message": "Dear candidate, you are selected at Infosys. Pay Rs 1500 as registration fee. Contact hr.infosys@gmail.com"}))
    #print(search_similar_posts.invoke({"message": "Hello, how are you?"}))
    #print(scam_type_stats.invoke({"scam_type": "upfront_fee"}))
    #print(scam_type_stats.invoke({"scam_type": "xyz"}))
    print(check_email.invoke({"email" : "hr.infosys@gmail.com"}))
    print(check_email.invoke({"email" : "hr@infosys.com"}))
    print(check_email.invoke({"email" : "hello"}))