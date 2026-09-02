import shutil
import subprocess

from typing import List
from pathlib import Path
from tempfile import TemporaryDirectory

from QuoteEngine.quote_model import QuoteModel
from QuoteEngine.ingestor_interface import IngestorInterface


class PDFIngestor(IngestorInterface):
    """Implementation of IngestorInterface for PDF files."""

    allowed_extensions = ['pdf']

    @classmethod
    def can_ingest(cls, path: str) -> bool:
        """Check if the file extension can be ingested according to allowed extensions."""
        extension = Path(path).suffix.lower().lstrip('.')
        return extension in cls.allowed_extensions
        
    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse the PDF file and return a list of QuoteModel objects."""
        if not cls.can_ingest(path):
            raise ValueError(
                f'Cannot ingest file with extension: '
                f'{Path(path).suffix}'
            )

        source_path = Path(path)

        if not source_path.is_file():
            raise FileNotFoundError(
                f'PDF file not found: {source_path}'
            )

        if shutil.which('pdftotext') is None:
            raise RuntimeError(
                'The pdftotext executable is not installed.'
            )

        try:
            with TemporaryDirectory() as temporary_directory:
                output_path = (Path(temporary_directory) / 'extracted.txt')

                subprocess.run(['pdftotext', str(source_path), str(output_path)],
                               check=True, capture_output=True, text=True, timeout=30,)

                lines = output_path.read_text(encoding='utf-8').splitlines()

        except subprocess.CalledProcessError as exc:
            error_message = exc.stderr.strip()

            raise ValueError(
                f'Unable to extract PDF text from '
                f'{source_path}: {error_message}'
            ) from exc

        except subprocess.TimeoutExpired as exc:
            raise TimeoutError(f'PDF conversion timed out: {source_path}') from exc
        
        except UnicodeError as exc:
            raise ValueError(
                f'Invalid text encoding extracted from '
                f'{source_path}'
            )

        quotes = []

        for line in lines :
            if ' - ' not in line:
                continue

            body, author = line.strip().split(' - ', 1)

            body = body.strip().strip('"')
            author = author.strip().strip('"')

            quotes.append(QuoteModel(body, author))

        return quotes
