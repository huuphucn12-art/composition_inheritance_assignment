import pandas as pd
import pyarrow as pa
from abc import ABC, abstractmethod
from deltalake import DeltaTable,write_deltalake


class WriteStrategy(ABC):
    def __init__(self,target_path):
        self.target_path = target_path

    @abstractmethod
    def load(self, df: pd.DataFrame) -> None:
        pass

class Overwrite(WriteStrategy):
    def __init__(self, target_path):
        super().__init__(target_path)
    def load(self, df):
        df.to_parquet(self.target_path,index=False)
    
class Merge(WriteStrategy):
    def __init__(self, target_path, merge_key):
        super().__init__(target_path)
        self.merge_key = merge_key

    def load(self, df):
        if not DeltaTable.is_deltatable(self.target_path):
            write_deltalake(self.target_path, df, mode="overwrite")
            return
        dt = DeltaTable(self.target_path)

        dt.merge(
            source=pa.Table.from_pandas(df, preserve_index=False),
            predicate=f"target.{self.merge_key} = source.{self.merge_key}",
            source_alias="source",
            target_alias="target",
        )\
        .when_matched_update_all()\
        .when_not_matched_insert_all()\
        .execute()


class TargetLoad:
    def __init__(self, write_strategy: WriteStrategy):
        self.write_strategy = write_strategy

    def save(self, df: pd.DataFrame) -> None:
        self.write_strategy.load(df)