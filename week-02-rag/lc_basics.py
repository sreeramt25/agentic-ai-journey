from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")


prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a SQL tutor. Answer in one sentence."),
    ("human", "Explain {topic} for a {level}."),
])

filled = prompt.invoke({"topic": "GROUP BY", "level": "beginner"})
print(filled.to_messages())

reply = model.invoke(filled)
print(reply.content)