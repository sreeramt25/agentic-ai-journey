def search(message):
    print("1. search ran")
    if "fee" in message:
        return ["Real scam post: pay Rs 2000 registration fee"]
    return []

def write_report(evidence):
    print("2. write_report ran (paid API call)")
    return f"Report based on {len(evidence)} example(s)"

def investigate_small(message):
    evidence = search(message)
    if not evidence:
        return "No evidense is Found"
    return write_report(evidence)


print(investigate_small("Pay a fee to get the job"))
print(investigate_small("Hello, how are you?"))