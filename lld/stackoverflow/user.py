from question import Questions
from answer import Answers
from comment import Comment

class Users:
    def __init__(self, email, username):

        self.email = email
        self.username = username
        self.questions = []
        self.answers = []
        self.comments = []
        self.reputation = 0
    
    def ask_question(self, title, content, tags):
        question = Questions(self, title, content, tags)
        self.questions.append(question)
        self.update_reputation(5)
        return question
    
    def answer_question(self, question, content):
        answer = Answers(self, question, content)
        self.answers.append(answer)
        question.add_answer(answer)
        self.update_reputation(10)
        return answer
    
    def update_reputation(self, value):
        self.reputation += value
    
    def comment_on(self, answer, comment_content):
        comment = Comment(self, comment_content, answer)
        answer.add_comment_on_answers(comment)
        self.comments.append(comment)
        self.update_reputation(2)
