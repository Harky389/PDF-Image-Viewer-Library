from PySide6 import QtWidgets
from widgets import BookTile
from models import SeriesInfo
from reader import ViewerWindow
from .library_scanner import LibraryScanner
from .cover_loader import CoverLoader
import time
import random

class LibraryViewer(QtWidgets.QWidget):
    """
    A widget that displays a library of books in a grid layout.

    Attributes:
        main_layout: The main layout of the widget.
        search_bar: A QLineEdit for searching books by author or title.
        scroll_area: A QScrollArea that contains the grid of book tiles.
        grid: A QGridLayout that holds the book tiles.
        tiles: A list of BookTile widgets representing the books in the library.
        cover_loader: An instance of CoverLoader for loading book covers.
    """

    def __init__(self, main_folder, books):
        """
        Initializes the LibraryViewer widget.

        Args:
            main_folder: The root directory of the library.
            books: A list of SeriesInfo objects representing the books in the library.
        """

        super().__init__()

        start = time.perf_counter()
        random.shuffle(books)
        self.books = books
        self.tiles = []
        self.cover_loader = CoverLoader()
        self.main_folder = main_folder

        self.main_layout = QtWidgets.QVBoxLayout(self)

        # Search Bar
        self.search_bar = QtWidgets.QLineEdit()
        self.search_bar.setPlaceholderText("Search by author or title...")
        self.search_bar.textChanged.connect(self._filter_library)

        self.main_layout.addWidget(self.search_bar)

        # Scroll Area
        self.scroll_area = QtWidgets.QScrollArea()
        self.scroll_area.setWidgetResizable(True)

        container = QtWidgets.QWidget()
        self.grid = QtWidgets.QGridLayout(container)

        self._load_tiles(self.books)
        self._display_tiles(self.tiles)

        self.scroll_area.setWidget(container)
        self.main_layout.addWidget(self.scroll_area)

        print(time.perf_counter() - start)

    def _open_series(self, series: SeriesInfo):
        """
        Opens the selected series in a new ViewerWindow.

        Finds the series in the library using LibraryScanner and initializes a ViewerWindow with the found series.

        Args:
            series: A SeriesInfo object representing the selected series.
        """

        found = LibraryScanner.select_book(self.main_folder, series.author, series.title)
        self.viewer = ViewerWindow(found)
        self.viewer.resize(1920, 1080)
        self.viewer.show()

    def _filter_library(self, text):
        """
        Filters the displayed book tiles based on the search text.

        Lowecases the search text and checks if it is present in either the author
        or title of each series. Updates the displayed tiles to show only those that match the search criteria.

        Args:
            text: The search text entered by the user.
        """
        text = text.lower()

        if not text:
            self._display_tiles(self.tiles)
            return
        
        filtered_tiles = []

        for tile in self.tiles:
            if text in tile.series.author.lower() or text in tile.series.title.lower():
                filtered_tiles.append(tile)

        self._display_tiles(filtered_tiles)
        

    def _display_tiles(self, current_tiles):
        """
        Displays the given list of book tiles in the grid layout.

        Clears any existing tiles from the grid and adds the new tiles in a grid format.

        Args:
            current_tiles: A list of BookTile widgets to be displayed.
        """

        # Clear existing tiles
        for i in reversed(range(self.grid.count())):
            try:
                widget = self.grid.itemAt(i).widget() # type: ignore
                if widget is not None:
                    self.grid.removeWidget(widget)
                    widget.hide()
            except AttributeError:
                pass

        col = row = 0
        for tile in current_tiles:
            self.grid.addWidget(tile, row, col)
            tile.show()
            col += 1

            if col == 6:
                col = 0
                row += 1
        

    def _load_tiles(self, series_list):
        """
        Loads book tiles for the given list of series.

        For each series, it loads the cover image using CoverLoader and creates a BookTile widget.
        Connects the clicked signal of each tile to the open_series method and the author_clicked signal
        to the _author_search method.

        Args:
            series_list: A list of SeriesInfo objects representing the series to be displayed.
        """

        for series in series_list:
            cover = self.cover_loader.load_cover(series.volumes[0])
            tile = BookTile(series, cover)
            tile.clicked.connect(self._open_series)
            tile.author_clicked.connect(self._author_search)
            self.tiles.append(tile)

    def _author_search(self, author_name):
        """
        Filters the library to show only books by the specified author.

        Sets the search bar text to the author's name and calls filter_library to update the displayed tiles.

        Args:
            author_name: Name of the author to filter the library by.
        """
        self.search_bar.setText(author_name)
        self._filter_library(author_name)