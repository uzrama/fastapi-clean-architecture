class DomainException(Exception):
    """Base class for all domain-specific exceptions.

    Serve as the root exception for all custom errors within the
    application's business and infrastructure layers.
    """

    message: str

    def __init__(self, message: str):
        """Initialize the exception with a message."""
        self.message = message
        super().__init__(self.message)
