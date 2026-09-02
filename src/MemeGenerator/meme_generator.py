import random

from pathlib import Path
from uuid import uuid4

from PIL import Image, ImageDraw, ImageFont

class MemeEngine():
    """A class to generate memes by adding random quotes to random images."""

    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def _calculate_random_position(self, img_width: int, img_height: int):
        """Calculate a random position for body and author text."""
        x = random.randint(10, max(10, img_width - 250))
        y = random.randint(10, max(10, img_height - 100))
        return x, y

    def make_meme(self, img_path: str, text: str, author: str, width: int=500) -> str:
        """Generate a meme by adding a quote to an image.
        
        Args:
            img_path (str): The path to the image file.
            text (str): The quote text to add to the image.
            author (str): The author of the quote.
            width (int): The desired width of the meme image. Default=500 pixels.
        """
        with Image.open(img_path) as img:
            if img.width > width:
                ratio = width / float(img.width)
                height = int(ratio * img.width)  # Proportional resizing of image
                img = img.resize((width, height), Image.Resampling.LANCZOS)
                
            draw = ImageDraw.Draw(img)

            try:
                font = ImageFont.truetype("arial.ttf", size= 40)
            except IOError:
                font = ImageFont.load_default()

            x, y = self._calculate_random_position(img.width, img.height)
            
            caption = f'"{text}"\n - {author}'

            draw.text((x, y), caption, font=font, fill=(255, 255, 255))

            output_path = self.output_dir / f'meme-{uuid4().hex}.jpg'

            img.save(output_path)

        return str(output_path)
