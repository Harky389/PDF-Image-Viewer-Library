from PySide6 import QtWidgets, QtCore, QtGui
from models import SeriesInfo

class BookTile(QtWidgets.QFrame):
    """
    A widget that displays information about a book series.

    Displays a cover page, title, author name and number of volumes
    for the associated book.

    Attributes:
        TILE_WIDTH: desired width for tile
        TILE_HEIGHT: desired heigth for tile
        series: SeriesInfo object that contains information on series
        pixmap: QPixmap object for series cover page
        layout: QVBoxLayout to contain all info widgets

    """

    clicked = QtCore.Signal(SeriesInfo) 
    author_clicked = QtCore.Signal(str)

    def __init__(self, series: SeriesInfo, pixmap: QtGui.QPixmap):
        """
        Initializes BookTile widget

        Args:
            series: SeriesInfo object that contains information on series
            pixmap: QPixmap object for series cover page
        """

        super().__init__()
        self.series = series
        self.pixmap = pixmap

        TILE_WIDTH = 350
        TILE_HEIGHT = 600

        layout = QtWidgets.QVBoxLayout(self)
        layout.setSpacing(4)
        layout.setContentsMargins(4,4,4,4)

        i = 0
        # this could be improved, most likely unstable
        cover_book = series.volumes[i]
        while "Available" in cover_book.title:
                i+=1
                cover_book = series.volumes[i]

        # Series Cover
        cover = QtWidgets.QLabel()
        cover.setPixmap(self.pixmap)
        cover.setFixedSize(TILE_WIDTH, TILE_HEIGHT)
        cover.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        # Series Title
        title = QtWidgets.QLabel(series.title)
        
        title_font = title.font()
        title_font.setPointSize(12)
        title_font.setBold(True)
        title.setFont(title_font)

        title.setWordWrap(True)
        title.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        title.setFixedWidth(TILE_WIDTH)

        # Series Author
        author = QtWidgets.QLabel(series.author)
        author.mousePressEvent = self.author_clicked_event

        author_font = author.font()
        author_font.setPointSize(12)
        author_font.setBold(True)
        author.setFont(author_font)

        metrics = QtGui.QFontMetrics(author.font())

        short_author = metrics.elidedText(
             series.author,
             QtCore.Qt.TextElideMode.ElideRight,
             300
        )
        author.setText(short_author)
        author.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        author.setFixedWidth(TILE_WIDTH)

        # Series Volume Count
        volume_count = QtWidgets.QLabel("Vols: " + str(len(series.volumes)))

        volume_count_font = volume_count.font()
        volume_count_font.setPointSize(12)
        volume_count_font.setBold(True)
        volume_count.setFont(volume_count_font)

        volume_count.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        volume_count.setFixedWidth(TILE_WIDTH)

        # TODO add pg count label, to know size of series? (maybe?)

        layout.addWidget(cover)
        layout.addWidget(title)
        layout.addWidget(author)
        layout.addWidget(volume_count)

    def mousePressEvent(self, event):
        """
        Emits clicked Signal on mouse press. Sends SeriesInfo
        to allow book to be found and opened.
        """
        self.clicked.emit(self.series)
        super().mousePressEvent(event)

    def author_clicked_event(self, event):
        """
        Emits author_clicked on mouse press. Send author info
        to filter search to author's series.
        """
        self.author_clicked.emit(self.series.author)

    def enterEvent(self, event):
        """
        Add border to tile when mouse enters BookTile's area.
        """
        self.setStyleSheet("""
            QFrame {
                border: 2px solid gray;
            }
     """)

    def leaveEvent(self, event):
        """
        Removes border from tile once mouse leaves BookTile's area.
        """
        self.setStyleSheet("")
