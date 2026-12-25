from vector_store import search

print("Type a question (or 'quit')")
while True:
    question = input("Ask: ")
    if question.strip().lower() == "quit":
        break
    for point in search(question):
        p = point.payload
        print(round(point.score, 3), "|", p["order_id"], "|", p["status"], "|", p["message"])