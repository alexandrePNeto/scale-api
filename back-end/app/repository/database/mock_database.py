class MockDatabse:
    def start_transaction() -> bool:
        print("Open database")
        return True

    def stop_transaction() -> bool:
        print("Close database")
        return True

    def get_user():
        return {1: {"name": "test"}}

    def check_login(user: str, password: str) -> bool:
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

def override_get_db() -> MockDatabse:
    return MockDatabse