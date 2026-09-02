from typing import List

from QuoteEngine.csv_ingestor import CSVIngestor
from QuoteEngine.docx_ingestor import DOCXIngestor
from QuoteEngine.ingestor_interface import IngestorInterface
from QuoteEngine.pdf_ingestor import PDFIngestor
from QuoteEngine.quote_model import QuoteModel
from QuoteEngine.txt_ingestor import TXTIngestor

class Ingestor(IngestorInterface):
    """Final class that combines all ingestors into one interface."""
    ingestors = [CSVIngestor, DOCXIngestor, PDFIngestor, TXTIngestor]

    @classmethod
    def can_ingest(cls, path: str) -> bool:
        """Check if any of the ingestors can ingest the file given."""
        for ingestor in cls.ingestors:
            if ingestor.can_ingest(path):
                return True
        return False

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse the file using the correct ingestor,"""
        for ingestor in cls.ingestors:
            if ingestor.can_ingest(path):
                return ingestor.parse(path)
        raise ValueError(f'No ingestor found for file: {path}')
