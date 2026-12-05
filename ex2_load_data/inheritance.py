import pandas as pd
import pyarrow as pa
from abc import ABC, abstractmethod
from deltalake import DeltaTable, write_deltalake

class BaseTargetWriter(ABC):
    def __init__(self, target_path: str):
        self.target_path = target_path

    @abstractmethod
    def write_overwrite(self, df: pd.DataFrame) -> None:
        pass

    @abstractmethod
    def merge_upsert(self, df: pd.DataFrame, merge_key: str) -> None:
        pass

class DeltaLakeWriter(BaseTargetWriter):
    def write_overwrite(self, df):
        write_deltalake(self.target_path, df, mode="overwrite")

    def merge_upsert(self, df, merge_key):
        if not DeltaTable.is_deltatable(self.target_path):
            write_deltalake(self.target_path, df, mode="overwrite")
            return

        dt = DeltaTable(self.target_path)
        dt.merge(
            source=pa.Table.from_pandas(df, preserve_index=False),
            predicate=f"target.{merge_key} = source.{merge_key}",
            source_alias="source",
            target_alias="target",
        )\
        .when_matched_update_all()\
        .when_not_matched_insert_all()\
        .execute()


class ParquetFileWriter(BaseTargetWriter):
    def write_overwrite(self, df):
        df.to_parquet(self.target_path,index=False) 

    def merge_upsert(self, df, merge_key) -> None:
        raise NotImplementedError("Parquet thuần không hỗ trợ ACID Merge/Upsert!")