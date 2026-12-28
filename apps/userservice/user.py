class User:
    def __init__(self, email: str, password_hash: str):
        self.email = email
        self.password_hash = password_hash


class UserRepository:
    def __init__(self):
        self.users = {}

    def add(self, user):
        self.users[user.email] = user

    def get_by_email(self, email):
        return self.users.get(email)


class UserService:
    def __init__(self, repo):
        self.repo = repo

    def user_exists(self, email):
        return self.repo.get_by_email(email) is not None


repo = UserRepository()                        # 1. create the storage
repo.add(User("a@example.com", "some-hash"))   # 2. save a user
service = UserService(repo)                    # 3. hand the storage to the service

print(service.user_exists("a@example.com"))    # True
print(service.user_exists("b@example.com"))    # False