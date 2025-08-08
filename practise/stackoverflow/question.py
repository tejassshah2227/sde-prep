class Question:
    def __init__(self, author, title, content, tags):
        self.id = id(self)
        self.author = author
        self.title = title
        self.content = content
        self.tags = tags
        self.user = None
        self.answers = []
    
    def add_answer(self, answer):
        pass