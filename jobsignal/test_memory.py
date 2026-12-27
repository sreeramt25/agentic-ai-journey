from agent import check_message

tests = [
    ("Dear candidate, you are selected at Infosys. Pay Rs 1500 as registration fee. Contact hr.infosys@gmail.com", "user-1"),
    ("Which warning sign is the most serious?", "user-1"),
    ("Hello, how are you?", "user-1"),
    ("Hello, how are you?", "user-2"),
]

for text, thread_id in tests:
    result = check_message(text, thread_id)
    print("MESSAGE:", text[:50], "|", thread_id)
    print("DETAILS:", result["details"])
    print("TOOLS  :", result["tools"])
    print("ANSWER :", result["answer"][:200])
    print("-" * 80)