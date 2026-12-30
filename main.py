from data import question_data
from question_model import Question
from quiz_brain import QuizBrain
import random

question_bank = []

r_data = random.choice(question_data) # this will randomly select a quation catagory type 

for question in r_data:
    question_text = question["text"]
    question_answer = question["answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)

quiz = QuizBrain(question_bank)

isEnd = False

while quiz.still_has_question and quiz.quiz_active:
    quiz.next_question()

print("\nQUIZ FINISHED!")
print(f"Your final score: {quiz.score}/{quiz.question_number}")    
