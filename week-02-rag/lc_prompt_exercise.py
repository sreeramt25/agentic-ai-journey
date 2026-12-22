from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a data analyst interview coach. Reply with only the question."),
    ("user", "Give me one {difficulty} interview question about {tool}.")])

filled = prompt.invoke({"difficulty":"easy","tool":"Power BI"})

reply = model.invoke(filled)
print(filled.to_messages())
print(type(reply).__name__)

print(100*'-')

print(reply.content)