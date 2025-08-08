from user import User
class Facebook:
    def __init__(self):
        self.users = {}
        
    def add_user(self, user):
        if isinstance(user, User):
            self.users[user.userid] = user
    
    
    def show_all_users(self):
        for user in self.users.values():
            print(f"\nUser: {user.name} ({user.email})")
            print("Details:")
            print(vars(user))

            if user.posts:  # Iterate over the user's posts
                print("\nPosts:")
                for post in user.posts:
                    print(f"   Post ID: {post.id}")
                    print(f"   Content: {post.content}")
                    print(f"   Likes: {len(post.likes)}")

                    # Print comments if they exist
                    if post.comments:
                        print("   Comments:")
                        for comment in post.comments:
                            print(f"      {vars(comment)}")  # Display full comment details
                    else:
                        print("   No comments yet.")
            else:
                print("   No posts yet.")
            