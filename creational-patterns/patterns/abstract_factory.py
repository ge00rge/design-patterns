from abc import ABC, abstractmethod

# Creates a prototype for inherited classes
class Document(ABC):
    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def close(self):
        pass

class PdfDocument(Document):
    def open(self):
        print("Opening PDF document")

    def close(self):
        print("Closing PDF document")

class WordDocument(Document):
    def open(self):
        print("Opening Word document")

    def close(self):
        print("Closing Word document")
