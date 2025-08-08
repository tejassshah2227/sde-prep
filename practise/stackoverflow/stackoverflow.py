'''
Users can post questions, answer questions, and comment on questions and answers.
Users can vote on questions and answers.
Questions should have tags associated with them.
Users can search for questions based on keywords, tags, or user profiles.
The system should assign reputation score to users based on their activity and the quality of their contributions.
The system should handle concurrent access and ensure data consistency.

'''
from user import User
from question import Question
class StackOverflow:
    def __init__(self):
        self.users = {}
        self.questions = {}
        self.answers = {}
    
    def create_user(self, username, email):
        user = User(username, email)
        self.users[user.username] = user
        return user
    
    def show_users(self):
        for user_id, user in self.users.items():
            print(f"\n{user.username}: {user.email}")
            for question in user.questions:
                print(f"\nQuestions:\t{vars(question)}")
            for answer in user.answers:
                print(f"\nAnswers:\t{vars(answer)}")
            
    
    def ask_question(self, user, title, content, tags):
        question = user.ask_question(title, content, tags)
        self.questions[question.id] = question
        return question
    
    def answer_question(self, user, question, answer_content):
        answer = user.answer_question(question, answer_content)
        self.answers[answer.id] = answer
        return answer