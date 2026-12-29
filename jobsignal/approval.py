def ask_human(file, action):
    answer = input(f"Move {file} to {action}? (yes/no): ")
    answer = answer.strip().lower()
    return answer == "yes"

if __name__ == "__main__":
    print(ask_human("msg1.txt", "quarantine"))
    print(ask_human("msg1.txt", "quarantine"))