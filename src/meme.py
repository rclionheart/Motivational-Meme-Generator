import os
import random

from argparse import ArgumentParser
from pathlib import Path

from .QuoteEngine import Ingestor, QuoteModel
from .MemeGenerator import MemeEngine

BASE_DIR = Path(__file__).resolve().parent

def generate_meme(path=None, body=None, author=None):
    """ Generate a meme given an path and a quote """
    img = None
    quote = None

    if path is None:
        images_path = BASE_DIR / "_data/photos/dog/"
        imgs = []
        for root, _, files in os.walk(images_path):
            for filename in files:
                image_path = Path(root) / filename

            if image_path.suffix.lower() in {'.jpg', '.jpeg', '.png'}:
                imgs.append(str(image_path))

        if not imgs:
            raise FileNotFoundError(
                f'No images found in: {images_path}'
            )

        img = random.choice(imgs)
    else:
        img = path

    if body is None:
        quote_files = [BASE_DIR / '_data/DogQuotes/DogQuotesTXT.txt',
                       BASE_DIR / '_data/DogQuotes/DogQuotesDOCX.docx',
                       BASE_DIR / '_data/DogQuotes/DogQuotesPDF.pdf',
                       BASE_DIR / '_data/DogQuotes/DogQuotesCSV.csv']
        quotes = []
        for quote_file in quote_files:
            quotes.extend(Ingestor.parse(str(quote_file)))

        quote = random.choice(quotes)
    else:
        if author is None:
            raise Exception('Author Required if Body is Used')
        quote = QuoteModel(body, author)

    meme = MemeEngine(str(BASE_DIR / 'tmp'))
    path = meme.make_meme(img, quote.body, quote.author)
    return path


if __name__ == "__main__":
    parser = ArgumentParser(description="Arguments for meme generator parsing.")

    parser.add_argument("path", type=str, help="Folder path for the image.")
    parser.add_argument("body", type=str, help="Quote body to add to the image.")
    parser.add_argument("author", type=str, help="Quote author to add to the image.")

    args = parser.parse_args()
    
    print(generate_meme(args.path, args.body, args.author))
