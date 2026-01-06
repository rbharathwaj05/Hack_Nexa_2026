from .nlp_engine import process_message

tests = [
    "Where is my order ORD123",
    "My delivery is late",
    "Cancel my order ORD999",
    "Hello there"
]

for t in tests:
    print(t)
    print(process_message(t))
    print("-" * 40)
