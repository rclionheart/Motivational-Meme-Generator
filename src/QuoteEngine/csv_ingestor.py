import csv
from typing import List

from .quote_model import QuoteModel
from .ingestor_interface import IngestorInterface


class CSVIngestor(IngestorInterface):
    """Implementation of IngestorInterface for CSV files."""

    @classmethod
    def can_ingest(cls, path: str) -> bool:
        """Check if the file extension can be ingested according to allowed extensions."""
        allowed_ext = ['csv']
        extension = path.split('.')[-1].lower()
        return extension in allowed_ext

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse the CSV file and return a list of QuoteModel objects."""
        quotes = []
        if not cls.can_ingest(path):
            raise ValueError(f'"Cannot ingest file with extension: {path.split(".")[-1]}"')
        try:
            with open(path, 'r', encoding='utf-8', newline='') as file:
                reader = csv.reader(file)
                next(reader, None)  # Skip the header row

                for line_number, row in enumerate(reader, start=2):
                    try:
                        body, author = row
                    except ValueError as exc:
                        raise ValueError(
                            f'Malformed CSV row: {line_number} : {row!r}'
                        ) from exc

                    quotes.append(QuoteModel(body, author))
                return quotes
        except FileNotFoundError as exc:
            raise FileNotFoundError(f'CSV file not found: {path}') from exc
        except (PermissionError, UnicodeError, csv.Error) as exc:
            raise ValueError(f'Unable to parse CSV file: {path}') from exc
