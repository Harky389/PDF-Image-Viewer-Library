from PySide6 import QtGui

class ImageCache:
    def __init__(self):
        self.cache = {}
    
    def store(self, page_num, pixmap):
        self.cache[page_num] = pixmap

    def get_page(self, page_num):
        return self.cache[page_num]
    
    def remove(self, page_num):
        del self.cache[page_num]

    def contains(self, page_num):
        return page_num in self.cache

    def remove_unwanted(self, wanted):
        for key in list(self.cache.keys()):
            if key not in wanted:
                self.remove(key)