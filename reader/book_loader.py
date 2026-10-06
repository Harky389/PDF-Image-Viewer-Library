from PySide6.QtGui import QImage, QPixmap
from PySide6.QtCore import QThreadPool, QRunnable, Slot
from models import BookInfo
from .image_cache import ImageCache
import fitz

class Worker(QRunnable):
    """
    Helper class for running a function in a QThreadPool.

    Worker wraps a function in a QRunnable so the function can 
    be executed on a thread managed by QThreadPool. This allows
    time-consuming work to run withour blocking the main thread.

    Args:
        fn: Function to execute.
    """

    def __init__(self, fn):
        """
        Initializes Worker object.

        Args:
            fn: Function to execute in the worker thread.
        """
        super().__init__()
        self.fn = fn

    @Slot()
    def run(self):
        """
        Executes the function assigned to the worker. 
        Called by QThreadPool when the worker is executed.
        """
        self.fn()

class BookLoader:

    def __init__(self):
        self.book = BookInfo
        self.doc = None # used if book a pdf
        self.render_scale = 1 # "
        self.page_count = 0
        self.cache = ImageCache()
        self.threadpool = QThreadPool()

    def preload(self, page):
        worker = Worker(
            lambda: self._ensure_loaded(page)
        )
        self.threadpool.start(worker)

    def load_book(self, book: BookInfo):
        DEFAULT_RENDER_WIDTH = 1200 # intentionally assumed render width
        # TODO: need to ask QT after layout is set to send actual 
        # render width to determine 

        self.book = book
        if self.book.type == "pdf":
            self.doc = fitz.open(self.book.path)
            self.determine_scale(DEFAULT_RENDER_WIDTH)
            self.page_count = self.doc.page_count
        else:
            self.page_count = len(
                list(self.book.path.iterdir())
            )
        
    def load_page(self, book_page) -> QPixmap | None: 
        if self.cache.contains(book_page):
            return self.cache.get_page(book_page)
        pixmap = None
        if self.book.type == 'pdf':
            pixmap = self.load_pdf_page(book_page)

        elif self.book.type == 'image':
            pixmap = self.load_image_page(book_page)

        self.cache.store(book_page, pixmap)
        return pixmap

    def _ensure_loaded(self, index):
        wanted = range(index - 5, index + 6)

        for page in wanted:
            if 0 <= page < self.page_count:
                if not self.cache.contains(page):
                    pixmap = None
                    if self.book.type == 'pdf':
                        pixmap = self.load_pdf_page(page)

                    elif self.book.type == 'image':
                        pixmap = self.load_image_page(page)
                    
                    self.cache.store(page, pixmap)
        
        self.cache.remove_unwanted(wanted)
    
        
    def load_pdf_page(self, index):
        assert self.doc is not None
        pix = self.doc[index].get_pixmap()

        #if pix.width < self.viewport_width:

        matrix = fitz.Matrix(self.render_scale, self.render_scale) 
        pix = self.doc[index].get_pixmap(matrix=matrix)

        image = QImage(
            pix.samples,
            pix.width, 
            pix.height,
            pix.stride, 
            QImage.Format.Format_RGB888
        )

        return QPixmap.fromImage(image)
        
    def load_image_page(self, index):
        page =  sorted(self.book.path.iterdir())[index]

        pixmap = QPixmap(str(page))
        
        return pixmap

    def determine_scale(self, viewport_width):
        assert self.doc is not None
        page = self.doc[0]

        page_width = page.rect.width
        scale_needed = viewport_width / page_width
        if scale_needed > 1:
            self.render_scale = 2

        else:
            self.render_scale = 1
    