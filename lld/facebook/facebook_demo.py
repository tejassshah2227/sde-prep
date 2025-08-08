from facebook import Facebook
from facebook import User
from error import Error
facebook = Facebook()

tejas = User("tej2227", "tejas shah", "tejas@gmal.com", 23)
sayali = User("sayali2225", "sayali shah", "sayali@gmal.com", 22)

facebook.add_user(tejas)
facebook.add_user(sayali)

tejas_post = tejas.create_post("this is my first post")


sayali.add_comment_on_post(tejas_post, "Nice")
sayali.like(tejas_post)
facebook.show_all_users()

result = tejas.send_friend_req(sayali)
if isinstance(result, Error):
    print(result)  # Output: Error('Cannot send request to self')
else:
    print(result)


saurabh = User("saurabh2225", "saurabh shah", "saurabh@gmal.com", 24)
saurabh.send_friend_req(tejas)
saurabh.send_friend_req(sayali)

tejas.show_friends()
sayali.show_friends()