from typing import Any


class User:

    def __init__(self, id, username) -> None:
        self.id = id
        self.username = username


user_1 = User("001", "Angela")

print(user_1.username)
