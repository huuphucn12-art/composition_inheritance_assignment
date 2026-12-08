# File này dành cho việc xem trước dữ liệu trong source 
# Cách chạy: python -m part2.source.overview

import json
import sqlite3
import pandas as pd
from pathlib import Path
from part2.utility.logs import get_logger

logger = get_logger("overview")

logger.info("View question data in json format")
with open("part2/source/question.json", mode="r", encoding="utf-8") as file:
    du_lieu = json.load(file)
print(json.dumps(du_lieu, indent=4, ensure_ascii=False))
print("\n")

logger.info("View question data in database")
with sqlite3.connect("part2/source/question.db") as connection: 
    df = pd.read_sql_query("SELECT * FROM question",connection)
    print(df)
print("\n")


logger.info("View question query data using graphql")
query = Path("part2/source/question.gql").read_text(encoding="utf-8")
print(query)
print("\n")