from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a data analyst interview coach. Reply with only the question."),
    ("human", "Give me one {difficulty} interview question about {tool}."),
])

chain = prompt | model | StrOutputParser()

answer = chain.invoke({"difficulty": "easy", "tool": "Excel"})

print(type(answer).__name__)
print(answer)
print(isinstance(answer, str))