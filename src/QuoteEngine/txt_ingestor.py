from typing import List

from QuoteEngine.quote_model import QuoteModel
from QuoteEngine.ingestor_interface import IngestorInterface


class TXTIngestor(IngestorInterface):
    """Implementation of IngestorInterface for TXT files."""

    @classmethod
    def can_ingest(cls, path: str) -> bool:
        """Check if the file extension can be ingested according to allowed extensions."""
        allowed_ext = ['txt']
        extension = path.split('.')[-1].lower()
        return extension in allowed_ext

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse the TXT file and return a list of QuoteModel objects."""
        quotes = []
        if not cls.can_ingest(path):
            raise ValueError(f'Cannot ingest file with extension: {path.split(".")[-1]}')
        try:
            with open(path, encoding='utf-8-sig') as file:
                for line in file:
                    if ' - ' in line:
                        body, author = line.strip().split(' - ', 1)
                        quotes.append(QuoteModel(body, author))
                return quotes
        except FileNotFoundError as exc:
            raise FileNotFoundError(f'TXT file not found: {path}') from exc
        except PermissionError as exc:
            raise PermissionError(f'Cannot read TXT file: {path}') from exc
        except UnicodeError as exc:
            raise ValueError(f'Invalid text encoding: {path}') from exc