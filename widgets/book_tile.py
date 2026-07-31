from PySide6 import QtWidgets, QtCore
from models import SeriesInfo
from library.cover_loader import CoverLoader

class BookTile(QtWidgets.QFrame):
    clicked = QtCore.Signal(SeriesInfo)

    def __init__(self, series: SeriesInfo):
        super().__init__()
        self.series = series

        layout = QtWidgets.QVBoxLayout(self)

        i = 0
        cover_book = series.volumes[i]
        while "Available" in cover_book.title:
                i+=1
                cover_book = series.volumes[i]

        cover = QtWidgets.QLabel()
        pixmap = CoverLoader.load_cover(cover_book)
        cover.setPixmap(
             pixmap.scaled(
                  350,
                  800,
                  QtCore.Qt.KeepAspectRatio,
                  QtCore.Qt.SmoothTransformation
             )
        )
        cover.setFixedSize(350, 800)
        cover.setAlignment(QtCore.Qt.AlignCenter)

        title = QtWidgets.QLabel(series.title)
        title.setAlignment(QtCore.Qt.AlignCenter)
        title.setFixedWidth(150)

        author = QtWidgets.QLabel(series.author)
        author.setAlignment(QtCore.Qt.AlignCenter)
        author.setFixedWidth(150)

        layout.addWidget(cover)
        layout.addWidget(title)
        layout.addWidget(author)


    def mousePressEvent(self, event):
        self.clicked.emit(self.series)
        super().mousePressEvent(event)
