from datetime import datetime
class Comment:
    def __init__(self, author, comment, answer):
        self.author = author
        self.comment = comment
        self.answer = answer
        self.created_date = datetime.now()
        