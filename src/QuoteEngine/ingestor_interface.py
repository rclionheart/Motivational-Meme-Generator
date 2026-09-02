from abc import ABC, abstractmethod
from typing import List

from QuoteEngine.quote_model import QuoteModel


class IngestorInterface(ABC):

    @classmethod
    @abstractmethod
    def can_ingest(cls, path: str) -> bool:
        """Check if the file extension can be ingested according to allowed extensions."""
        pass

    @classmethod
    @abstractmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse the file and return a list of QuoteModel objects."""
        pass