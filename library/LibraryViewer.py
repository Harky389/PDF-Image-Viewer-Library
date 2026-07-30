from PySide6 import QtWidgets
from BookTile import BookTile
import time

class LibraryViewer(QtWidgets.QWidget):
    def __init__(self, books):
        super().__init__()

        start = time.perf_counter()

        self.books = books

        self.layout = QtWidgets.QVBoxLayout(self)

        self.search_bar = QtWidgets.QLineEdit()
        self.layout.addWidget(self.search_bar)

        self.scroll_area = QtWidgets.QScrollArea()
        self.scroll_area.setWidgetResizable(True)

        container = QtWidgets.QWidget()
        self.grid = QtWidgets.QGridLayout(container)

        row = col = 0
        i = 0 
        for series in self.books:
            # for testing (don't need to load everybook)
            if i > 24:
                break

            tile = BookTile(series)
            tile.clicked.connect(self.open_series)

            self.grid.addWidget(tile, row, col)

            col+=1

            if col == 6:
                col = 0
                row += 1

            i+=1

        self.scroll_area.setWidget(container)
        self.layout.addWidget(self.scroll_area)

        print(time.perf_counter() - start)


    def open_series(self, author, title):
        # TODO: implement
        pass

