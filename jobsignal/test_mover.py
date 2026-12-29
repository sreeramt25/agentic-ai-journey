from pathlib import Path
from mover import move_to_quarantine
from uuid import uuid4

base = Path(__file__).parent
file = f"test_move_{uuid4()}.txt"

source = base / "inbox" / file
destination = base / "quarantine" / file

# Test 1: Source missing
print("TEST 1:", move_to_quarantine(file))

# Test 2: Successful movement
source.write_text("Test message", encoding="utf-8")
print("TEST 2:", move_to_quarantine(file))

# Test 3: Destination already exists
source.write_text("Another test message", encoding="utf-8")
print("TEST 3:", move_to_quarantine(file))

# Clean up test files
source.unlink(missing_ok=True)
destination.unlink(missing_ok=True)