import json
import sqlite3
import requests
from abc import ABC, abstractmethod
from pathlib import Path

class SourceReader(ABC):
    @abstractmethod
    def read(self, credentials: dict[str, str]) -> list:
        pass


class GraphQLReader(SourceReader):
    def __init__(self, url: str, query: str, simulate_retry: int = 0):
        self.url = url
        self.query = query
        self.simulate_retry = simulate_retry

    def read(self, credentials):
        if self.simulate_retry > 0:
            self.simulate_retry -= 1
            raise ConnectionError("HTTP 429 Too Many Requests (Simulated)")

        headers = {**credentials, "Content-Type": "application/json"}
        variables = {"categorySlug": "", "skip": 30, "limit": 10, "filters": {}}
        payload = {"query": self.query, "variables": variables}
        
        try:
            respone = requests.post(self.url, json=payload, headers=headers)
            respone.raise_for_status()
            json_data = respone.json()
            data = json_data.get("data", {})
            problemsetQuestionList = data.get("problemsetQuestionList", {})
            questions = problemsetQuestionList.get("questions", [])
            return questions
        
        except Exception:
            return []
        
class JsonFileReader(SourceReader):
    def __init__(self, file_path: Path):
        self.file_path = file_path

    def read(self, credentials):
        with self.file_path.open("r", encoding="utf-8") as f:
            return json.load(f)


class DbReader(SourceReader):
    def __init__(self, db_path: Path, db_query: str):
        self.db_path = db_path
        self.db_query = db_query

    def read(self, credentials):
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(self.db_query).fetchall()
            return [dict(row) for row in rows]
