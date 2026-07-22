from PySide6 import QtWidgets

class LibraryViewer(QtWidgets.QWidget):
    def __init__(self, books):
        super().__init()

        self.books = books

        self.layout = QtWidgets.QVBoxLayout(self)

        self.searchbar = QtWidgets.QLineEdit()
        self.searchbar.setPlaceholderText("Search...")
        self.searchbar.textChanged.connect(self.filter_books)

        self.list_widget = QtWidgets.QListWidget()

        self.layout.addWidget(self.searchbar)
        self.layout.addWidget(self.list_widget)

        self.load_books(self.books)

