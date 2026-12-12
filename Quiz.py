# Sustainability: Quiz 

import json
import random

with open("data.json") as f:
    quiz_data = json.load(f)

random.shuffle(quiz_data)
score = 0
question_number = 1

letters = ['A', 'B', 'C', 'D']

print("Welcome to the Sustainability quiz! Here, we will test your knowledge across the Sustainability Agenda with 5 multiple choice questions.\n")

for question in quiz_data:
    print(f"Question {question_number}: {question['question']}")
    options = question['options']
    random.shuffle(options)
    
    for i, option in enumerate(options):
        print(f"{letters[i]}. {option}")
    
    answer = input("Your answer (A, B, C, or D): ").upper()
    
    if answer in letters:
        selected_option = options[letters.index(answer)]
        if selected_option == question['answer']:
            print("Correct!\n")
            score += 1
        else:
            print(f"Incorrect! The correct answer is: {question['answer']}\n")
    else:
        print("Invalid input. Please enter A, B, C, or D.\n")
    
    question_number += 1

print(f"Quiz completed! Your final score is: {score}/{len(quiz_data)}")
