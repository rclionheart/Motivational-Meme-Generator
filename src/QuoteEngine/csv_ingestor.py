import pandas as pd

from typing import List

from QuoteEngine.quote_model import QuoteModel
from QuoteEngine.ingestor_interface import IngestorInterface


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
        if not cls.can_ingest(path):
            raise ValueError(f'"Cannot ingest file with extension: {path.split(".")[-1]}"')

        quotes = []
        try:
            with open(path, 'r', encoding='utf-8', newline='') as file:
                df_reader = pd.read_csv(file, skiprows=1, header=None)

                for line_number, row in enumerate(df_reader.values, start=2):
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
        
        except (PermissionError, UnicodeError) as exc:
            raise ValueError(f'Unable to parse CSV file: {path}') from exc

        except pd.errors.EmptyDataError as exc:
            raise ValueError(f'No data found in CSV file: {path}') from exc
