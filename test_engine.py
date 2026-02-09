from ai_engine import AIEngine

ai = AIEngine()

print("Type 'exit' to stop\n")

while True:
    question = input("You: ")
    if question.lower() == "exit":
        break

    answer = ai.get_response(question)
    print("Bot:", answer)
