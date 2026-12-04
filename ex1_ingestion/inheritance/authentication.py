from .connector import *
from pathlib import Path

class NoAuthGraphQLConnector(GraphQLConnector, ABC):
    def authenticate(self):
        return {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}


class NoAuthJsonConnector(JsonConnector, ABC):
    def authenticate(self):
        return {}


class BasicAuthDBConnector(DBConnector, ABC):
    def authenticate(self):
        if not self.db_user or not self.db_password:
            raise PermissionError("Please type your username, password")
        if self.db_user != "phuc" or self.db_password != "16122007":
            raise PermissionError("Your user name or password is not valid") 
        return {"db_user": self.db_user}
