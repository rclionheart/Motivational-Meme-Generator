from pathlib import Path
from uuid import uuid4

from PIL import Image, ImageDraw, ImageFont

class MemeEngine():
    """A class to generate memes by adding random quotes to random images."""

    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def make_meme(self, img_path: str, text: str, author: str, width: int=500) -> str:
        """Generate a meme by adding a quote to an image.
        
        Args:
            img_path (str): The path to the image file.
            text (str): The quote text to add to the image.
            author (str): The author of the quote.
            width (int): The desired width of the meme image. Default=500 pixels.
        """
        img = Image.open(img_path)
        ratio = width / img.width
        height = int(img.height * ratio)  # Proportional resizing of image
        img = img.resize((width, height))
        draw = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("arial.ttf", size= 40)
        except IOError:
            font = ImageFont.load_default()
        position_body = (50, 250)  # Body text position
        position_author = (50, 300)  # Author text position
        text_color = (255, 255, 255)  # Generic white color

        draw.text(position_body, text, fill=text_color, font=font)  # Body of text
        draw.text(position_author, author, fill=text_color, font=font)  # Author of text

        filename = f'meme-{uuid4().hex}.jpg'
        output_path = self.output_dir / filename

        img.save(output_path)

        return str(output_path)
