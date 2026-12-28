class User:

    def __init__(self, id, username) -> None:
        self.id = id
        self.username = username
        self.followers = 0
        self.following = 0

    def follow(self, user):
        self.following += 1
        user.followers += 1

    def print_out(self):
        print(
            f"ID: {self.id}, USER: {self.username}, FOLLOWERS: {self.followers}, FOLLOWING {self.following}"
        )


user_1 = User("001", "Angela")
user_2 = User("002", "Jack")

print(user_1.username)
user_1.follow(user_2)
user_1.print_out()
user_2.print_out()
