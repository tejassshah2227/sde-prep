class Answers:
  def __init__(self, user, question, content):
    self.id = id(self)
    self.user = user
    self.question = question
    self.content = content
    self.comments = []
  
  def show_details(self):
    print(f"User: {self.user}, Question: {self.question}, Content: {self.content}, Comments: {self.comments}")
  
  def add_comment_on_answers(self, comment):
    self.comments.append(comment)