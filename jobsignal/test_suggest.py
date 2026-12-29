from triage import suggest

tests = [
    {
        "error": True,
        "tools": [],
        "details": None
    },
    {
        "error": False,
        "tools": ["scam_type_stats"],
        "details": None
    },
    {
        "error": False,
        "tools": [],
        "details": {"payment_requested": True}
    },
    {
        "error": False,
        "tools": [],
        "details": {"payment_requested": False}
    }
]

for result in tests:
    print(suggest(result))