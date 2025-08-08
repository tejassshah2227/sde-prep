from post import Post
from comment import Comment
from error import Error
class RequestError(Exception):  # No need to import Exception
    """Custom exception for friend request errors."""
    pass

class User:
    def __init__(self, userid, name,email, age):
        self.userid = userid
        self.name = name
        self.email = email
        self.age = age
        
        self.posts = []
        self.friends = set()
    
    def create_post(self, post_content):
        post = Post(self, post_content)
        if isinstance(post, Post):
            self.posts.append(post)
            return post
        return None
    
    def add_comment_on_post(self, post, comment_content):
        comment = Comment(self, post, comment_content)
        if isinstance(comment, Comment):
            post.add_comment(comment)
        
    def like(self, post):
        print(f"****{self.name} liked a : {post.user.name}'s post :{post.content}****")
        post.add_likes(self)
    
    def send_friend_req(self, friend):
        
        if friend.userid != self.userid:
            if friend.userid not in self.friends:
                self.friends.add(friend)
                friend.friends.add(self)
                return "Friend request sent successfully"
        else:
            raise RequestError("Cannot send request to self")
    
    def show_friends(self):
        print(f"\n\nShowing {self.name}'s friends:")
        for friend in self.friends:
            print(vars(friend))