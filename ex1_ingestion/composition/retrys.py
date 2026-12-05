import time
from abc import ABC, abstractmethod

class RetryStrategy(ABC):
    @abstractmethod
    def execute(self, operation):
        pass


class NoRetry(RetryStrategy):
    def execute(self, operation):
        return operation()


class BasicBackoffRetry(RetryStrategy):
    def __init__(self, max_retries = 3):
        self.max_retries = max_retries
        self.basic_delay = 0.4

    def execute(self, operation):
        for attempt in range(1, self.max_retries + 1):
            try:
                return operation()
            except Exception as e:
                print(f"Error while fetching question data: Retry: {attempt}/{self.max_retries}")
                if attempt == self.max_retries:
                    raise TimeoutError(f"Rate limit while fetching question information; retries exhausted")
                time.sleep(self.basic_delay)
