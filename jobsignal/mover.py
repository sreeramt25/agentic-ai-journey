from pathlib import Path

base = Path(__file__).parent

def move_to_quarantine(file):
    old_path = base/"inbox"/file
    quarantine = base/"quarantine"
    quarantine.mkdir(exist_ok= True)
    new_path = quarantine/file
    if not old_path.exists():
        print("Source file not found")
        return None
    if  new_path.exists():
        print("Destination file already exists")
        return None
    old_path.rename(new_path)
    return new_path

if __name__ == "__main__":
    result = move_to_quarantine("test.txt")
    print(result.parent.name, "/", result.name)