# Data Analyst Interview Coach

An AI interview coach for entry-level data analyst roles, built with Python and the OpenAI API.

## Features
- Asks interview questions on SQL, Python, Excel, Power BI, or statistics
- Asks one question at a time, like a real interview
- Remembers the whole conversation, so feedback is based on your actual answers
- Gives feedback at the end: what you did well and what to improve
- Handles common errors (missing key, invalid key, no internet) without crashing

## Demo
```
coach: Which topic would you like to choose: SQL, Python, Excel, Power BI, or statistics?
Type 'quit' to exit.
You: SQL , 2 mcq only
coach: Question 1 of 2:

Which SQL clause is used to filter rows?

A. ORDER BY
B. WHERE
C. GROUP BY
D. SELECT
You: B
coach: Question 2 of 2:

Which SQL function counts the number of rows?

A. SUM()
B. AVG()
C. COUNT()
D. MAX()
You: C
coach: You did well:
You answered both SQL questions correctly: WHERE filters rows, and COUNT() counts rows.
Tip: Keep practicing common SQL clauses and aggregate functions by writing small queries.

Improve:
You could strengthen your understanding by learning when to use WHERE versus GROUP BY and HAVING.
Tip: Try grouping data and filtering the grouped results with HAVING.
You: quit
Goodbye!
```

## Tech Used
- Python
- OpenAI API (model: `gpt-5.6-luna`)
- python-dotenv

## Setup
1. Clone the repo and go to the project folder:
   ```
   git clone https://github.com/sreeramt25/agentic-ai-journey.git
   cd agentic-ai-journey/week-01-foundations/interview_coach
   ```
2. Create and activate a virtual environment (Windows):
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Install the requirements:
   ```
   pip install -r requirements.txt
   ```
4. Create a `.env` file in this folder with your OpenAI API key:
   ```
   OPENAI_API_KEY=your-key-here
   ```

## How to Run
```
python interview_coach.py
```
Type `quit` to exit, or `feedback` to get feedback early.

## What I Learned
- How to connect an LLM to Python using the OpenAI API
- How to overcome the stateless behaviour of an LLM by sending the full conversation history
- How to handle API errors so the app doesn't crash