class Post:
    def __init__(self, user, contents):
        self.id = id(self)
        self.contents = contents
        self.user = user
        self.comments = []
        self.likes = set()
    
    def add_comment(self, comment):
        self.comments.append(comment)
        
      