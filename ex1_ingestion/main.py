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
        "json_path" : [source_path/"question.json", bronze_path/"json"/"data.parquet"],
        "db_path" : [source_path/"question.db", bronze_path/"database"/"data.parquet"],
        "graphql_path" : [source_path/"question.gql", bronze_path/"graphql"/"data.parquet"],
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
        print(f"[{name}] Get {len(records)} records")
        print(f"Sample: {records[0]}\n")


    logger.info("Extract data from source using Composition\n")
    print("1. GraphQL Pipeline (NoAuth + ExponentialBackoffRetry)")
    graphql_pipeline = DataIngestionConnector(
        reader=GraphQLReader(graphql_url, graphql_query, simulate_retry=2),
        auth=NoAuth(),
        retry=BasicBackoffRetry(max_retries=3),
    )

    gql_data = graphql_pipeline.ingest()
    print(f"   Successfully get: {gql_data[0]}\n")
    graphql_pipeline.load(gql_data,destination_path["graphql_path"][1])

    print("2. Json Pipeline (NoAuth + NoRetry)")
    json_pipeline = DataIngestionConnector(
        reader= JsonFileReader(destination_path["json_path"][0]),
        auth = NoAuth(),
        retry = NoRetry()
    )
    json_data = json_pipeline.ingest()
    print(f"   Successfully get: {json_data[0]}\n")
    json_pipeline.load(json_data,destination_path["json_path"][1])

    print("3. Database Pipeline (Auth + NoRetry)")
    db_pipeline = DataIngestionConnector(
        reader = DbReader(destination_path["db_path"][0],db_query),
        auth = BasicDbAuth(db_user,db_password),
        retry = NoRetry()
    )
    db_data = db_pipeline.ingest()
    print(f"   Successfully get: {db_data[0]}\n")
    db_pipeline.load(db_data,destination_path["db_path"][1])

if __name__ == "__main__":
    main()