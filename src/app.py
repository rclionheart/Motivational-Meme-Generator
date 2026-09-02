import random
import os
import requests
import tempfile
from pathlib import Path
from flask import Flask, render_template, abort, request, url_for
from MemeGenerator import MemeEngine
from QuoteEngine import Ingestor

BASE_DIR = Path(__file__).resolve().parent  # Relative path handling

app = Flask(__name__)

meme = MemeEngine(str(BASE_DIR / 'static'))


def setup():
    """ Load all resources """

    quote_files = [BASE_DIR / '_data/DogQuotes/DogQuotesTXT.txt',
                   BASE_DIR / '_data/DogQuotes/DogQuotesDOCX.docx',
                   BASE_DIR / './_data/DogQuotes/DogQuotesPDF.pdf',
                   BASE_DIR / './_data/DogQuotes/DogQuotesCSV.csv']

    quotes = []

    for quote_file in quote_files:
        quotes.extend(Ingestor.parse(str(quote_file)))

    images_path = BASE_DIR / "_data/photos/dog/"

    imgs = []

    for p in images_path.rglob("*"):
        if p.suffix.lower() in {'.jpg', '.jpeg', '.png'}:
            imgs.append(str(p))    

    return quotes, imgs


quotes, imgs = setup()


@app.route('/')
def meme_rand():
    """ Generate a random meme """
    img = random.choice(imgs)
    quote = random.choice(quotes)
    generated_path = Path(meme.make_meme(img, quote.body, quote.author))
    path = url_for('static', filename=generated_path.name)
    return render_template('meme.html', path=path)


@app.route('/create', methods=['GET'])
def meme_form():
    """ User input for meme information """
    return render_template('meme_form.html')


@app.route('/create', methods=['POST'])
def meme_post():
    """ Create a user defined meme """
    image_url = request.form['image_url']
    body = request.form['body']
    author = request.form['author']

    temporary_path = None
    try:
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()

        with tempfile.NamedTemporaryFile(
            suffix='.jpg',
            delete=False,
        ) as temporary_file:
            temporary_file.write(response.content)
            temporary_path = temporary_file.name

        generated_path = Path(meme.make_meme(temporary_path, body, author))

        path = url_for(
            'static',
            filename=generated_path.name,
        )

    except requests.RequestException as exc:
        abort(400, description=f'Unable to download image: {exc}')

    finally:
        if temporary_path is not None:
            Path(temporary_path).unlink(missing_ok=True)

    return render_template('meme.html', path=path)


if __name__ == "__main__":
    app.run()
