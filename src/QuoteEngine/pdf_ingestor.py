import pdftotext
from typing import List

from .quote_model import QuoteModel
from .ingestor_interface import IngestorInterface


class PDFIngestor(IngestorInterface):
    """Implementation of IngestorInterface for PDF files."""

    @classmethod
    def can_ingest(cls, path: str) -> bool:
        """Check if the file extension can be ingested according to allowed extensions."""
        allowed_ext = ['pdf']
        extension = path.split('.')[-1].lower()
        return extension in allowed_ext

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse the PDF file and return a list of QuoteModel objects."""
        quotes = []
        if not cls.can_ingest(path):
            raise ValueError(f'Cannot ingest file with extension: {path.split(".")[-1]}')

        try:
            with open(path, 'rb') as file:
                pdf = pdftotext.PDF(file)
        except FileNotFoundError as exc:
            raise FileNotFoundError(f'PDF file not found: {path}') from exc
        except PermissionError as exc:
            raise PermissionError(f'Cannot read PDF file: {path}') from exc
        except (OSError, RuntimeError) as exc:
            raise ValueError(f'Unable to parse PDF file: {path}') from exc
        except pdftotext.Error as exc:
            raise ValueError(f'Unable to parse PDF file: {path}') from exc

        for page in pdf:
            for line in page.splitlines():
                if ' - ' in line:
                    body, author = line.strip().split(' - ', 1)
                    body = body.strip('"')  # Remove excess quotation marks
                    author = author.strip('"')  # Remove excess quotation marks
                    quotes.append(QuoteModel(body, author))
        return quotes
