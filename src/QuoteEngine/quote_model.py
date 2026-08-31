class QuoteModel:
    """Class representing a quote with its body and author."""

    def __init__(self, body: str, author: str):
        self.body = body
        self.author = author

    def __repr__(self) -> str:
        """Return string representation of QuoteModel for debugging."""
        return f'QuoteModel(body={self.body!r}, author={self.author!r})'

    def __str__(self) -> str:
        """Return string representation of QuoteModel."""
        return f'"{self.body}" - {self.author}'