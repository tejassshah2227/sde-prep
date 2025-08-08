from facebook import Facebook
from user import User
class Demo:
    def run(self):
        facebook = Facebook()
        tejas = User("tejasshah2227", "Tejas Shah","abc@gmail.com")
        print(f"\n{vars(tejas)}")
        
        sayali = User("sayali2227", "Sayali Shah","sayali@gmail.com")
        print(f"\n{vars(sayali)}")
        
        saurabh = User("saurabh2227", "saurabh Shah","saurabh@gmail.com")
        print(f"\n{vars(saurabh)}")
        
        facebook.add_users(tejas)
        facebook.add_users(sayali)
        facebook.add_users(saurabh)
        
        facebook.show_users()
        print("\nAdding friends")
        tejas.add_friend(sayali)
        
        
        print("\n Tejas post")
        tejas_post = tejas.post("Tejas's first post")
        tejas.show_posts()
        
        print("\n like post")
        sayali.like(tejas_post)
        
        print("\n like post")
        saurabh.like(tejas_post)
        print("\n Adding friends")
        saurabh.add_friend(sayali)
        
        print("\nShow Tejas friends")
        tejas.show_friends()
        print("\nShow Sayali friends")
        sayali.show_friends()
        print("\n Comment")
        sayali.comment("Nice Pic",tejas_post )
        print("\n Show post")
        tejas.show_posts()
demo = Demo()
demo.run()