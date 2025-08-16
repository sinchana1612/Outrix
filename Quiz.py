import json
import random

def load_questions(filename):
    try:
        with open(filename, 'f') as file:
            return json.load(file)
    except:
        print("Failed to load questions!.")
        return []

def ask_question(Q):
    print("\n" + Q['question'])
    options = Q['options']
    random.shuffle(options)

    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    
    while True:
        try:
            choice = int(input("Give Your answer (1-5): "))
            if 1 <= choice <= 5:
                return options[choice - 1] == Q['answer']
            else:
                print("Choose between 1-5 only.")
        except:
            print("Enter a valid number.")

def main():
    score = 0
    questions = load_questions('questions.json')
    random.shuffle(questions)

    print("=== Welcome to the Quiz ===")
    for q in questions:
        if ask_question(q):
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer: {q['answer']}")

    print(f"\n Final Score: {score}/{len(questions)}")

if __name__ == "__main__":
    main()
