from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

def ask(question, temperature):
    response = client.chat.completions.create(model="gpt-4.1-mini",messages=[{'role':'user','content':question}],
                                              temperature=temperature)
    reply = response.choices[0].message.content
    return reply

question = "Suggest one name for a coffee shop. Reply with only the name."
for i in range(3):
    print(ask(question,temperature=0))

for i in range(3):
    print(ask(question,temperature=1.5))