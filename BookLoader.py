import ImageCache
from PySide6 import QtGui
import fitz
import time

class BookLoader:

    def __init__(self):
        self.book = None
        self.doc = None # used if book a pdf
        self.cache = ImageCache.ImageCache()

    def preload(self, page):
        self.ensure_loaded(page)


    def load_book(self, book):
        self.book = book
        
    def load_page(self, book_page) -> QtGui.QPixmap: 
        if self.cache.contains(book_page):
            print("Cache hit:", book_page)
            return self.cache.get_page(book_page)
        
        else:
            print("Preload miss:", book_page)
        
        print("Cache miss:", book_page)
        if self.book.type == 'pdf':
            self.doc = fitz.open(self.book.path)
            pixmap = self.load_pdf_page(book_page)

        elif self.book.type == 'image':
            pixmap = self.load_image_page(book_page)
        
        self.cache.store(book_page, pixmap)
        return pixmap

    def ensure_loaded(self, index):

        wanted = range(index - 5, index + 6)

        for page in wanted:
            if 0 <= page < self.book.page_count:
                if not self.cache.contains(page):
                    if self.book.type == 'pdf':
                        pixmap = self.load_pdf_page(page)

                    elif self.book.type == 'image':
                        pixmap = self.load_image_page(page)
                    
                    self.cache.store(page, pixmap)
        
        self.cache.remove_unwanted(wanted)
    
        
    def load_pdf_page(self, index):
        start = time.time()
        matrix = fitz.Matrix(2, 2) #2x resolution
        pix = self.doc[index].get_pixmap(matrix=matrix)
        print("Render time:", time.time()-start)

        image = QtGui.QImage(
            pix.samples,
            pix.width, 
            pix.height,
            pix.stride, 
            QtGui.QImage.Format_RGB888
        )

        return QtGui.QPixmap.fromImage(image)
        
    def load_image_page(self, index):
        page =  sorted(self.book.path.iterdir())[index]

        pixmap = QtGui.QPixmap(str(page))
        
        return pixmap