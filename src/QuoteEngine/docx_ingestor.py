from typing import List
from docx import Document

from QuoteEngine.quote_model import QuoteModel
from QuoteEngine.ingestor_interface import IngestorInterface


class DOCXIngestor(IngestorInterface):
    """Implementation of IngestorInterface for DOCX files."""

    @classmethod
    def can_ingest(cls, path: str) -> bool:
        """Check if the file extension can be ingested according to allowed extensions."""
        allowed_ext = ['docx']
        extension = path.split('.')[-1].lower()
        return extension in allowed_ext

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse the DOCX file and return a list of QuoteModel objects."""
        quotes = []
        if not cls.can_ingest(path):
            raise ValueError(f'Cannot ingest file with extension: {path.split(".")[-1]}')
        try:
            doc = Document(path)
        except FileNotFoundError as exc:
            raise FileNotFoundError(f'DOCX file not found: {path}') from exc
        except ModuleNotFoundError as exc:
            raise ModuleNotFoundError(f'DOCX module not found: {path}') from exc
        except PermissionError as exc:
            raise PermissionError(f'Cannot read DOCX file: {path}') from exc
        for para in doc.paragraphs:
            if ' - ' in para.text:
                body, author = para.text.strip().split(' - ', 1)
                body = body.strip('"')  # Remove excess quotation marks
                author = author.strip('"')  # Remove excess quotation marks
                quotes.append(QuoteModel(body, author))
        return quotes
