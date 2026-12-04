import sys
import requests
import json
import time
import sqlite3
import pandas as pd
from pathlib import Path
from logs import get_logger

query = """
    query getProblems($categorySlug: String, $limit: Int, $skip: Int, $filters: QuestionListFilterInput) {
        problemsetQuestionList: questionList(
            categorySlug: $categorySlug
            limit: $limit
            skip: $skip
            filters: $filters
        ) 
        {
            questions: data {
                questionId
                title
                difficulty
                categoryTitle
                acRate
                isPaidOnly
            }
        }
    }
"""
url = "https://leetcode.com/graphql"


def fetch_question_data(logger, skip=0):
    variables = {"categorySlug": "", "skip": skip, "limit": 10, "filters": {}}
    payload = {"query": query, "variables": variables}
    max_retries = 4

    for attempt in range(max_retries):
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            if response.status_code == 200:
                json_data = response.json()

                data = json_data.get("data", {})
                problemsetQuestionList = data.get("problemsetQuestionList", {})
                questions = problemsetQuestionList.get("questions", [])
                return questions

            elif response.status_code == 429:
                if attempt == max_retries:
                    logger.error(
                        f"Rate limit while fetching question information; retries exhausted: skip={skip}",
                    )
                    return []
                logger.warning(
                    f"HTTP 429 while fetching question information; skip={skip}, retry attempt={attempt + 1}/{max_retries}",
                )
                time.sleep(2)

            else:
                logger.error(
                    f"API connection error while fetching question information: skip={skip}, http_status={response.status_code}",
                )
                return []

        except Exception as e:
            logger.exception("Error while fetching quesition data")
            logger.exception(e)
            return []


def load_json(logger, source_path, data):
    try:
        json_path = source_path / "question.json"
        with open(json_path, mode="w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
    except:
        logger.exception("Error while writing data into json format")
        sys.exit()

def load_database(logger, source_path, data):
    try:
        database_path = source_path / "question.db"
        df = pd.DataFrame(data)
        connection = sqlite3.connect(database_path)
        df.to_sql("question", connection, if_exists="replace", index=False)

        connection.close()
    except Exception as e:
        logger.exception("Error while writing data into database")
        sys.exit()
        

def main():
    logger = get_logger("setup")
    source_path = Path("source")

    logger.info("Setup step initialization")

    print("  --- Write json format data ---")
    json_question= fetch_question_data(logger,skip= 0)
    load_json(logger,source_path,json_question)
    print(f"  --- Write completed: {len(json_question)} question data retrived")

    print("  --- Write database format data ---")
    db_question = fetch_question_data(logger, skip=20)
    load_database(logger,source_path,db_question)

    logger.info("Setup step completed successfully")
main()