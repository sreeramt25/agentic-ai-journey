from agent import check_message
from triage import suggest
from uuid import uuid4

tests = [
    {
        "text": "Congratulations! Selected at TCS. Pay Rs 2500 refundable security deposit to confirm.",
        "expected": "quarantine"
    },
    {
        "text": "Your interview is scheduled for Monday at 10 AM. Please bring your resume.",
        "expected": "keep"
    },
    {
        "text": "Work from home. Earn Rs 5000 daily. Pay Rs 999 activation fee.",
        "expected": "quarantine"
    },
    {
        "text": "We received your application for the Data Analyst position. Our recruitment team will contact you.",
        "expected": "keep"
    },
    {
        "text": "You are selected without an interview. Send Rs 1500 for your offer letter to our UPI ID.",
        "expected": "quarantine"
    },
    {
        "text": "Python Developer vacancy. Skills required: Python, SQL and REST APIs. Apply through our careers portal.",
        "expected": "keep"
    },
    {
        "text": "Airport ground staff job guaranteed. Pay Rs 3500 uniform charges before joining.",
        "expected": "quarantine"
    },
    {
        "text": "Thank you for attending the technical interview. We will update you regarding the next round.",
        "expected": "keep"
    }
]



correct = 0
false_alarms = 0
missed = 0
reviews = 0

for test in tests:
    thread_id = f"eval-{uuid4()}"
    report = check_message(test["text"],thread_id)
    actual = suggest(report)
    if actual == test["expected"]:
        correct += 1
    elif test["expected"] == 'keep' and actual == 'quarantine':
        false_alarms+=1
    elif test["expected"] == 'quarantine' and actual == 'keep':
        missed+=1
    elif actual == 'review':
        reviews+=1
    print("Expected:", test["expected"], "| Actual:", actual)

accuracy = (correct / len(tests)) * 100

print("Correct:", correct)
print("False alarms:", false_alarms)
print("Missed:", missed)
print("Reviews:", reviews)
print("Accuracy:", accuracy, "%")