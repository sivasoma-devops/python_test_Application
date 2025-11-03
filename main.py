import json
import random
import time
import os

def load_questions(category):
    with open(f"questions/{category}.json", "r") as file:
        return json.load(file)

def ask_question(q):
    print(f"\nQ: {q['question']}")
    for i, option in enumerate(q['options'], 1):
        print(f"  {i}. {option}")
    while True:
        try:
            choice = int(input("\nEnter your choice (1-4): "))
            if 1 <= choice <= 4:
                break
            else:
                print("Choose between 1-4 only.")
        except ValueError:
            print("Enter a valid number!")
    if q['options'][choice - 1] == q['answer']:
        print("✅ Correct!")
        return True
    else:
        print(f"❌ Wrong! Correct answer: {q['answer']}")
        print(f"📘 Explanation: {q['explanation']}")
        return False

def main():
    os.system('clear' if os.name != 'nt' else 'cls')
    print("=" * 50)
    print("🧠 LINUX KNOWLEDGE TEST TOOL")
    print("=" * 50)
    print("\nChoose a topic:")
    print("1. Linux Architecture")
    print("2. Linux File System")
    print("3. Basic Commands")
    print("4. Exit")

    choice = input("\nEnter your choice: ")
    categories = {"1": "architecture", "2": "filesystem", "3": "commands"}
    
    if choice not in categories:
        print("Exiting...")
        return

    questions = load_questions(categories[choice])
    random.shuffle(questions)

    score = 0
    for q in questions:
        if ask_question(q):
            score += 1
        time.sleep(1)

    print("\n📊 Final Score:", score, "/", len(questions))
    print("👍 Great job! Keep practicing Linux fundamentals.")

if __name__ == "__main__":
    main()

