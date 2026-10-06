from models import BookInfo
from PySide6.QtCore import QBuffer, QIODevice, Qt
from PySide6.QtGui import QPixmap, QImage
from pathlib import Path
import os
from diskcache import Cache
import fitz

class CoverLoader:

    # path to cover cache directory
    cache_dir = Path(os.environ["LOCALAPPDATA"]) / "Reader" / ".cache" / "cover_cache"

    def __init__(self):
        """
        Initializes the CoverLoader class and sets up the cache directory.
        If the cache directory does not exist, it will be created.

        Attributes:
            cache_dir: Path to the cover cache directory
            cache: DiskCache object for caching cover images
        """
        self.cache = Cache(self.cache_dir)

    def load_cover(self, book: BookInfo) -> QPixmap:
        """
        Loads the cover image for a given book. 
        
        Uses the book's path as a key to check if the cover image is already cached.
        If the cover image is cached, it will be loaded from the cache. Otherwise, 
        it will be generated and cached.
        
        Args:
            book: A BookInfo object representing the book for which to load the cover image.
        """

        key = str(book.path.resolve())

        # check if cover is already cached
        if key in self.cache:
            png_data = self.cache[key]
            image = QImage.fromData(png_data, "PNG") #type: ignore
            return QPixmap.fromImage(image)

        print("CACHE MISS")
        # generate cover image
        if book.type == 'pdf':
            pix = fitz.open(book.path)[0].get_pixmap()
            image = QImage(
                        pix.samples,
                        pix.width, 
                        pix.height,
                        pix.stride, 
                        QImage.Format.Format_RGB888
                    )

        else:
            page = sorted(book.path.iterdir())[0]
            image = QImage(str(page))

        # create an in-memory buffer to write image data into
        buffer = QBuffer()
        buffer.open(QIODevice.OpenModeFlag.WriteOnly)

        # scale image to fit within 350x600 while maintaining aspect ratio
        image = image.scaled(
            350,
            600,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        # encodes QImage to PNG format, then writes to buffer
        image.save(buffer, "PNG") #type: ignore

        # gets buffer data as bytes
        png_data = bytes(buffer.data()) #type: ignore

        # uses PNG bytes to store image in cache
        self.cache[key] = png_data

        return QPixmap.fromImage(image)
                    