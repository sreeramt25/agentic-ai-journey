from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()


def ask(question):

    response = client.chat.completions.create(model='gpt-5.6-luna',messages=[{"role":"user","content":question}])
    reply = response.choices[0].message.content
    return reply

answer = ask("What is an API in one sentence?")
print(answer)