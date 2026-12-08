from abc import abstractmethod, ABC


class BaseConnector(ABC):

    @abstractmethod
    def authenticate(self):
        pass

    @abstractmethod
    def fetch_with_retry(self, credentials):
        pass

    @abstractmethod
    def parse(self, raw_data):
        pass

    def extract(self):
        credentials = self.authenticate()
        raw_data = self.fetch_with_retry(credentials)
        return self.parse(raw_data)


class GraphQLConnector(BaseConnector, ABC):
    def __init__(self, url: str, query: str):
        self.url = url
        self.query = query

    def parse(self, raw_data):
        data = raw_data.get("data", {})
        problemsetQuestionList = data.get("problemsetQuestionList", {})
        questions = problemsetQuestionList.get("questions", [])
        return questions

class JsonConnector(BaseConnector, ABC):
    def __init__(self, file_path):
        self.file_path = file_path

    def parse(self, raw_data):
        return raw_data


class DBConnector(BaseConnector, ABC):
    def __init__(self, db_path, db_query, db_user, db_password):
        self.db_path = db_path
        self.db_query = db_query

        self.db_user = db_user
        self.db_password = db_password

    def parse(self, raw_data):
        return raw_data
