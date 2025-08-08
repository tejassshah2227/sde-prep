class Comment:
    def __init__(self, user, post, comments):
      self.id = id(self)
      self.user = user
      self.post = post
      self.comments = comments
      