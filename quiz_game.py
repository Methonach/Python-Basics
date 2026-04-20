# Python quiz game 

questions = ("What is the capital of France?",
             "What is the largest planet in our solar system?",
             "Which element has the chemical symbol 'O'?",
             "Who painted the Mona Lisa?")

options = (("A. Paris", "B) London", "C) Rome", "D) Berlin"),
           ("A. Earth", "B) Jupiter", "C) Mars", "D)) Venus"),
           ("A. Oxygen", "B) Hydrogen", "C) Carbon", "D)) Nitrogen"),
           ("A. Vincent van Gogh", "B) Pablo Picasso", "C. Leonardo da Vinci", "D. Michelangelo"))

answers = ("A", "B", "D", "C", "B") 
guesses = []
score = 0 
question_num = 0

for question in questions: 
    print("------------------------------")
    print(question) 
    for option in options[question_num]: 
        print(option)

    guess = input("Enter (A, B, C, or D): ").upper()
  #  guess = guess.upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1

print("------------------------------")
print("RESULTS")
print( "======================") 

print("answers: ", end="") 
for answer in answers: 
    print(answer, end=" ") 
print() 
print("guesses: ", end="") 

for guess in guesses:   
    print(guess, end=" ")
print()


score = int(score / len(questions) * 100) 
print(f"Your score is: {score}%")
