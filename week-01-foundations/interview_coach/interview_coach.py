from dotenv import load_dotenv
from openai import OpenAI
import openai
import os

MODEL = "gpt-5.6-luna"

SYSTEM_PROMPT ='''You are a senior data analyst interviewing a candidate for an entry-level data analyst role.
Start by asking which topic they want: SQL, Python, Excel, Power BI, or statistics.
Then ask one short interview question at a time on that topic, and wait for their answer before asking the next.
Keep every question beginner-to-entry level; avoid senior-level topics.
After 5 questions, or when the candidate types "feedback", give short feedback:
what they did well and what they should improve, with one tip for each. Use plain text only, no markdown.'''


def get_api_key():
    """Load OPENAI_API_KEY from .env, or raise ValueError if missing."""
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")

    if api_key == "" or api_key is None:
        raise ValueError("OPENAI_API_KEY not found")
    return api_key
        

def chat(client, history):
    """Send the conversation history to the model and return the reply text."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=history)
    reply = response.choices[0].message.content
    return reply


def main():
    """Run the Data Analyst Interview Coach chat loop."""
    try:
        key = get_api_key()
        client = OpenAI(api_key=key)
    except ValueError as e:
        print("Setup problem:", e)
        return 
    history = [{'role':'system', 'content':SYSTEM_PROMPT}, {'role':'user', 'content':"Hi, I'm ready for my interview."}]
    try:
        reply = chat(client, history=history)
    except openai.APIError as e:
        print("Couldn't start the interview:", e)
        return
    print('coach:', reply)
    print("Type 'quit' to exit.")
    history.append({'role':'assistant', 'content':reply})

    while True:
        text = input("You: ")
        if text.strip().lower() == 'quit':
            break
        history.append({'role':'user', 'content':text})
        try:
            reply = chat(client, history=history)

        except openai.AuthenticationError:
            print("Your API key is invalid. Check .env.")
            return
        except openai.RateLimitError:
            print("Rate limit or no credit left. Check your OpenAI billing or too many requests. Try again later.")
            return
        except openai.APIConnectionError:
            print("Can't reach OpenAI. Check your internet.")
            history.pop()
            continue
        except openai.APIError as e:
            print("OpenAI error:", e)
            history.pop()
            continue
        
        history.append({'role':'assistant', 'content':reply})
        print('coach:', reply)
    print('Goodbye!')
    

if __name__ == "__main__":
    main()