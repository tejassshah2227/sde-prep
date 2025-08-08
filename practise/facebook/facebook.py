class Facebook:
    def __init__(self):
        self.users = {}
    
    def add_users(self, user):
        self.users[user.userid] = user
    
    def show_users(self):
        print("users")
        for user_id, user in self.users.items():
            print(f"{user_id}: {user.name}")
    