class Post:
    def __init__(self, user, content):
        self.id  = id(self)
        self.user = user
        self.content = content
        self.comments  = []
        self.likes = set()
    
    def add_comment(self, comment):
        self.comments.append(comment)
    
    def add_likes(self, user):
        self.likes.add(user)
        
        