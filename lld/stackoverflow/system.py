from typing import Dict
from user import Users
from question import Questions
from answer import Answers
class StackOverflow:
    def __init__(self):
        self.users: Dict[int, Users] = {}
        self.questions: Dict[int, Questions] = {}
        self.answers: Dict[int, Answers] = {}
    
    def create_user(self, email, user_name):
        user_id = len(self.users) + 1
        user = Users(email, user_name)
        self.users[user_id] = user
        return user

    def show_users(self):
        for id, user in self.users.items():
                print(f"{id}: {user.username}, {user.email}")
                
    def ask_question(self, user, title, content, tags):
        question = user.ask_question(title, content, tags)
        self.questions[question.id] = question
        return question
    
    def answer_question(self, user, question, answer_content):
        answer = user.answer_question(question, answer_content)
        print(f"answer:{answer}")
        self.answers[answer.id] = answer
        return answer
    
    def make_comment(self, user, answer, content):
        return user.comment_on(answer, content)
            
    def vote_answer(self, user, answer, value):
        pass
    
    def vote_question(self, user, question, value):
        pass
    
    def search_questions(self, query):
        pass
    
    def get_question_by_user(self, user):
        return user.questions
    
    def get_user(self, user_id):
        return self.users.get(user_id)
    
    def get_question(self, question_id):
        pass
    
    def get_answer(self, ans_id):
        pass
    