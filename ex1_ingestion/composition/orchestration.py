from .authentication import AuthProvider
from .reader import SourceReader
from .retrys import RetryStrategy 
import pandas as pd

class DataIngestionConnector:
    def __init__(self, reader: SourceReader, auth: AuthProvider, retry: RetryStrategy):
        self.reader = reader
        self.auth = auth
        self.retry = retry

    def ingest(self):
        credentials = self.auth.get_credentials()
        return self.retry.execute(lambda: self.reader.read(credentials))
    
    def load(self, data, path):
        if not data:
            return False
        df = pd.DataFrame(data)
        df.to_parquet(path,index=False)
        return True