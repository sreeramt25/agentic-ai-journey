from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

def ask(question, system_prompt):
    response = client.chat.completions.create(model='gpt-5.6-luna',messages=[{"role":"system","content":system_prompt},{"role":"user","content":question}])
    reply = response.choices[0].message.content
    return reply

answer1 = ask("What is an API?","You are a pirate. Answer in one sentence.")
answer2 = ask("What is an API?","You explain things to a 10-year-old. Answer in one sentence.")

print(answer1)
print(answer2)