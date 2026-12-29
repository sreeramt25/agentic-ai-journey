from pathlib import Path
from agent import check_message
from approval import ask_human
from mover import move_to_quarantine
from uuid import uuid4

inbox_path = Path(__file__).parent / "inbox"





def read_inbox():
    rows = []
    for file in sorted(inbox_path.glob("*.txt")):
        rows.append({"file": file.name, "text": file.read_text(encoding="utf-8")})
    return rows

  
def suggest(result):
    if result["error"]:
        return "review"
    if "scam_type_stats" in result["tools"]:
        return "quarantine"
    if result["details"] and result["details"]["payment_requested"]:
        return "quarantine"
    return "keep"

def check_inbox():
    messages = read_inbox()
    results=[]

    for msg in messages:
        thread_id = f"{msg['file']}-{uuid4()}"
        print("Thread ID:", thread_id)
        report = check_message(msg["text"], thread_id)
        results.append({"file" : msg["file"], "details" : report["details"], "tools" : report["tools"], "answer" : report["answer"], "error" : report["error"]})

    return results


if __name__ == "__main__":
    results = check_inbox()
    for r in results:
        action = suggest(r)
        print(r["file"], "| tools:", r["tools"])
        print("suggested action:",action)      
        print(r["answer"][:150])
        if action == "quarantine":
            if ask_human(r["file"],action):
                move_to_quarantine(r["file"])
                print("moved")
            else:
                print("left in inbox")
        print("-" * 60)

    