class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 0
        self.score = 0
        self.question_list   = question_list
        self.quiz_active = True

    def still_has_question(self):
        if self.question_number <= len(self.question_list)-1:
            return True
        else:
            return False 
    
    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1 
        user_input = input(f"Q.{self.question_number}: {current_question.text} (True/False)").title()
        if user_input == "Exit":
            self.quiz_active = False
            return    
        self.check_answer(user_input, current_question.answer)
    
    def check_answer(self, user_input, correct_answer):
        if user_input == correct_answer :
            print ("you got right !")
            self.score += 1
        else:
            print("That's wrong. ")
        print(f"the correct answer was {correct_answer}") 
        print(f"your current score is {self.score}/{self.question_number}")
        print("\n")   

