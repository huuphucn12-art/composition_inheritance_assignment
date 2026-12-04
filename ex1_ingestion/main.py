from pathlib import Path

import logging
import sys

def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(
            logging.Formatter(
                fmt="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )
        )
        logger.addHandler(handler)
        logger.propagate = False
    logger.setLevel(logging.INFO)
    return logger

from inheritance import *
from composition import *

def main() -> None:
    logger = get_logger("ingestion\n")
    source_path = Path("source")
    bronze_path = Path("bronze")

    destination_path = {
        "json_path" : [source_path/"question.json", bronze_path/"json"],
        "db_path" : [source_path/"question.db", bronze_path/"database"],
        "graphql_path" : [source_path/"question.gql", bronze_path/"graphql"],
    }

    graphql_url = "https://leetcode.com/graphql"
    graphql_query = destination_path["graphql_path"][0].read_text(encoding="utf-8")

    db_user = "phuc"
    db_password = "16122007"
    db_query = "SELECT * FROM question"

    logger.info("Extract data from source using Inheritance\n")
    inh_connectors = [
        ("GraphQL (NoAuth + Retry)", BasicRetryNoAuthGraphQLConnector(graphql_url,graphql_query)),
        ("JSON (NoAuth + NoRetry)", NoRetryNoAuthJsonConnector(destination_path["json_path"][0])),
        ("Database (Auth + NoRetry)", NoRetryBasicAuthDBConnector(destination_path["db_path"][0],db_query,db_user,db_password)),
    ]
    for name, connector in inh_connectors:
        records = connector.extract()
        print(f"[{name}] Lấy {len(records)} bản ghi")
        print(f"Mẫu: {records[0]}\n")


if __name__ == "__main__":
    main()