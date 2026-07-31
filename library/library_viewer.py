from PySide6 import QtWidgets, QtCore
from widgets import BookTile
from models import SeriesInfo
from reader import ViewerWindow
from . import LibraryScanner
import time

class LibraryViewer(QtWidgets.QWidget):
    def __init__(self, main_folder, books):
        super().__init__()

        start = time.perf_counter()

        self.books = books
        self.main_folder = main_folder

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

    def open_series(self, series: SeriesInfo):
        self.scanner = LibraryScanner()
        found = self.scanner.select_book(self.main_folder, series.author, series.title)
        self.viewer = ViewerWindow(found)
        self.viewer.show()

