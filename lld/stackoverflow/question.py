class Questions:
    def __init__(self, author, title, content, tag):
        self.id = id(self)
        self.author = author
        self.title = title
        self.content = content
        self.tag = tag
        self.answers = []
    
    def add_answer(self, answer):
        if answer not in self.answers:
            self.answers.append(answer)