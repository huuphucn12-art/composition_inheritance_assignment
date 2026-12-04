from abc import ABC, abstractmethod

class AuthProvider(ABC):
    @abstractmethod
    def get_credentials(self) -> dict[str, str]:
        pass


class NoAuth(AuthProvider):
    def get_credentials(self):
        return {"User-Agent": "Mozilla/5.0"}


class BasicDbAuth(AuthProvider):
    def __init__(self, db_user: str, db_password: str):
        self.db_user = db_user
        self.db_password = db_password

    def get_credentials(self):
        if not self.db_user or not self.db_password:
            raise PermissionError("Please type your username, password")
        if self.db_user != "phuc" or self.db_password != "16122007":
            raise PermissionError("Your user name or password is not valid") 
        return {"db_user": self.db_user}

