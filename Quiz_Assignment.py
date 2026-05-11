quizzes = [{"question": "When did Nigeria become an independent country",
         "option": ["A. 1960", "B. 1963", "C. 1999", "D. 2003"],
         "answer": "A"},
        {"question": "What is the only continent with land in all four hemispheres?",
        "option": ["A. Asia","B. North America", "C. South America", "D. Africa"],
         "answer": "D"},
        {"question": "What is the largest desert in the world?",
         "option":["A. Africa", "B. Asia", "C. North America", "D. Antarctica"],
         "answer": "D"},
        {"question": "What is the only food that can never go bad?",
         "option": ["A. Rice", "B. Honey", "C. Sugar", "D. Water"],
         "answer": "B"},
        {"question": "What is the human body's largest organ?",
         "option":["A. Leg", "B. Head", "C. Skin", "D. Eyes"],
         "answer": "C"}
        ]

score = 0
question_num = 0
answers = []
for quiz in quizzes:
    print(quiz["question"])
    for option in quiz["option"]:
        print(option)
    answer = input("Enter (A, B, C, D: )").upper()
    answers.append(answer)
    if answer == quiz["answer"]:
        score += 1
        print("Correct!")
    else:
        print("Wrong!")
        print(f"{quiz["answer"]} is the correct option")
    question_num += 1

score = (score / question_num) * 100
print(f"Your final score is: {score}%")