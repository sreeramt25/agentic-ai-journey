from langchain_core.tools import tool


@tool
def get_email_domain(email:str) -> str:
    """ Return the part after '@' """
    return email.split('@')[1]

print(get_email_domain.name)
print(get_email_domain.description)

result = get_email_domain.invoke({"email":"xyz123@gmail.com"})
print(result)