from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")
prompt = ChatPromptTemplate.from_messages([
    ("system","You are a SQL tutor. Answer in exactly two sentences."),
    ("human","Explain {concept} using an example about {table}.")])
chain = prompt | model | StrOutputParser()

result = chain.invoke({"concept":"WHERE","table":"employees"})

print(result)