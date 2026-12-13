from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

def chat(messages):
    response = client.chat.completions.create(model='gpt-5.6-luna',messages=messages)
    reply = response.choices[0].message.content
    return reply

no_history = [{"role":"user","content":"What is my name?"}]
with_history = [{"role":"user","content":"my name is sreeram"},
                {"role":"assistant","content":"Nice to meet you, Sreeram!"},
                {"role":"user","content":"What is my name?"}]

answer1 = chat(no_history)
answer2 = chat(with_history)

print(answer1)

print(answer2)