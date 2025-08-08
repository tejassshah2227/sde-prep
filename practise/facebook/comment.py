class Comment:
    def __init__(self, comment_contents, post):
        self.id = id(self)
        self.comment_contents = comment_contents
        self.post = post
