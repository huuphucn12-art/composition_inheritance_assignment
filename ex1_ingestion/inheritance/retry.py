import json
import sqlite3
import requests
import time
from .authentication import *


class BasicRetryNoAuthGraphQLConnector(NoAuthGraphQLConnector):
    def fetch_with_retry(self, credentials: dict[str, str]):
        delay = 0.4
        variables = {"categorySlug": "", "skip": 30, "limit": 10, "filters": {}}
        payload = {"query": self.query, "variables": variables}
        max_retries = 4

        for attempt in range(max_retries):
            try:
                response = requests.post(
                    self.url,
                    json=payload,
                    headers=credentials,
                    timeout=5,
                )
                response.raise_for_status()
                json_data = response.json()
                return json_data


            except Exception:
                if attempt == max_retries:
                    print(
                        f"Rate limit while fetching question information; retries exhausted",
                    )
                    return []
                print(
                    f"HTTP 429 while fetching question information, retry attempt={attempt + 1}/{max_retries}",
                )
                time.sleep(delay)
                delay *= 2


class NoRetryNoAuthJsonConnector(NoAuthJsonConnector):
    def fetch_with_retry(self, credentials):
        with self.file_path.open("r", encoding="utf-8") as f:
            return json.load(f)


class NoRetryBasicAuthDBConnector(BasicAuthDBConnector):
    def fetch_with_retry(self, credentials):
        with sqlite3.connect(self.db_path) as connection:
            connection.row_factory = sqlite3.Row
            rows = connection.execute(self.db_query).fetchall()
            return [dict(row) for row in rows]
