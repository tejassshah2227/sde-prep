class Error:
    """Custom error class to return error messages."""
    def __init__(self, message):
        self.message = message

    def __repr__(self):
        return f"Error({self.message!r})"