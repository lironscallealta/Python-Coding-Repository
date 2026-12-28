class User:

    def __init__(self, id, username) -> None:
        self.id = id
        self.username = username
        self.followers = 0

    def print_out(self):
        print(f"ID: {self.id}, USER: {self.username}, FOLLOWERS: {self.followers}")


user_1 = User("001", "Angela")

print(user_1.username)
user_1.print_out()
