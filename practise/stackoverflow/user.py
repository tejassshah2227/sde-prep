from question import Question
from answer import Answer
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.questions = []
        self.answers = []
        self.reputaion = 0
    
    def ask_question(self, title, content, tags):
        question = Question(self, title, content, tags)
        self.questions.append(question)
        return question
    
    def show_questions(self):
        for question in self.questions:
            print(f"{vars(question)}")
    
    def answer_question(self, question, answer_content):
        answer = Answer(self, question, answer_content)
        self.update_reputation(5)
        self.answers.append(answer)
        return answer
    
    def update_reputation(self, reputation):
        self.reputaion += reputation