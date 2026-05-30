class LibraryException(Exception):
    """Excepción base de biblioteca."""
    pass

class BookNotFoundException(LibraryException):
    def __init__(self, isbn: str):
        super().__init__(f"El libro con ISBN {isbn} no está registrado.")

class NoCopiesAvailableException(LibraryException):
    def __init__(self, title: str):
        super().__init__(f"No quedan copias disponibles del libro: {title}.")