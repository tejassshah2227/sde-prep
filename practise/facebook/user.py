from post import Post
from comment import Comment
class User:
    def __init__(self, userid, name, email):
        self.userid = userid
        self.name = name
        self.email = email
        self.posts = []
        self.friends = set()
        
    
    def post(self, post_contents):
        post = Post(self, post_contents)
        self.posts.append(post)
        return post
        
    
    def like(self, post_to_like):
        print(f"\n {self.name} like {post_to_like.user.name}'s post")
        post_to_like.likes.add(self.userid)
        

    def comment(self, content, post_to_comment):
        
        comment = Comment(content, post_to_comment)
        print(f"{self.name} commented {content} on {post_to_comment.user.name}'s post")
        post_to_comment.add_comment(comment)
        
    
    def add_friend(self, friend):
        if isinstance(friend, User):
            if friend.userid != self.userid and friend.userid not in self.friends:
                self.friends.add(friend)
                friend.friends.add(self)
    
    def show_friends(self):
        for friend in self.friends:
            print(f"{vars(friend)}")
    
    def show_posts(self):
        for post in self.posts:
            post_dict = vars(post).copy()
            # Convert comments to just their contents
            post_dict['comments'] = [comment.comment_contents for comment in post.comments]
            # Optionally convert user object to user id or name
            post_dict['user'] = post.user.name
            print(post_dict)
        