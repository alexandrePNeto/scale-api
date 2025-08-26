from repository.database.database import Database

class UserController:
    def __init__(self, db: Database) -> None:
        self.db: Database = db

    def do_login(self, login: str, password: str) -> dict:
        if not self.db.check_login(user=login, password=password):
            return {
                "message": "Ops! Check your login again..."
            }

        return {
            "message": "Have a nice work!",
            "refresh_token": "r_token",
            "acess_token": "a_token",
            "time": 15000
        }