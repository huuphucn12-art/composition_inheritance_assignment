from pathlib import Path

from part2.utility.logs import get_logger
from .inheritance import *
from .composition import *

def main() -> None:
    print("MSSV: 25120125 | Tên: Nguyễn Hữu Phúc\n")

    logger = get_logger("ingestion")
    part2_path = Path(__file__).resolve().parents[1]
    source_path = part2_path / "source"
    stage_path = part2_path / "stage"

    destination_path = {
        "json_path" : [source_path/"question.json", stage_path/"json_data.csv"],
        "db_path" : [source_path/"question.db", stage_path/"db_data.csv"],
        "graphql_path" : [source_path/"question.gql", stage_path/"graphql_data.csv"],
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
        try:
            records = connector.extract()
            print(f"[{name}] Get {len(records)} records")
        except Exception as e:
            print(f"  !!!Error while extract {name} data from source, type: {type(e).__name__} :{e}")


    logger.info("Extract data from source using Composition\n")
    try:
        print("1. GraphQL Pipeline (NoAuth + BasicBackoffRetry)")
        graphql_pipeline = DataIngestionConnector(
            reader=GraphQLReader(graphql_url, graphql_query, simulate_retry=2),
            auth=NoAuth(),
            retry=BasicBackoffRetry(max_retries=3),
        )

        gql_data = graphql_pipeline.ingest()
        print(f"   Successfully get: {len(gql_data)} data\n")
        graphql_pipeline.load(gql_data,destination_path["graphql_path"][1])
    except Exception as e:
        print(f"  !!!Error while extract graphql data from source, type: {type(e).__name__} :{e}")

    try:
        print("2. Json Pipeline (NoAuth + NoRetry)")
        json_pipeline = DataIngestionConnector(
            reader= JsonFileReader(destination_path["json_path"][0]),
            auth = NoAuth(),
            retry = NoRetry()
        )
        json_data = json_pipeline.ingest()
        print(f"   Successfully get: {len(json_data)} data\n")
        json_pipeline.load(json_data,destination_path["json_path"][1])
    except Exception as e:
        print(f"  !!!Error while extract Json data from source, type: {type(e).__name__} :{e}")

    try:
        print("3. Database Pipeline (Auth + NoRetry)")
        db_pipeline = DataIngestionConnector(
            reader = DbReader(destination_path["db_path"][0],db_query),
            auth = BasicDbAuth(db_user,db_password),
            retry = NoRetry()
        )
        db_data = db_pipeline.ingest()
        print(f"   Successfully get: {len(db_data)} data\n")
        db_pipeline.load(db_data,destination_path["db_path"][1])
    except Exception as e:
        print(f"  !!!Error while extract database data from source, type: {type(e).__name__} :{e}")

if __name__ == "__main__":
    main()