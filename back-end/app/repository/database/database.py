class Database:
    def start_transaction(self) -> bool:
        print("INICIANDO BD")
        return True

    def stop_transaction(self) -> bool:
        print("FECHANDO BD")
        return True

    def check_login(self, user: str, password: str) -> bool:
        if not isinstance(user, str):
            return False

        if not isinstance(password, str):
            return False

        user_login: dict = {
            "test": "passwordHash"
        }

        if not user_login.get(user):
            return False

        return True

    def get_user(self):
        return {1: {"name": "Alice"}}

def get_db():
    db = Database()
    return db
