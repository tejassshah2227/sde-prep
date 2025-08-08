class Answer:
    def __init__(self, user, question, content):
        self.id = id(self)
        self.user = user
        self.question = question
        self.content = content