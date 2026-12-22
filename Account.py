class Account:
    max_failed: int = 3
    def __init__(self, username: str) -> None:
        self.username = username

    a, b = Account("Alice"), Account("bob")
    print(a.max_failed, b.max_failed)