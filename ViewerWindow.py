from PySide6 import QtWidgets, QtCore
import BookLoader

class MyWidget(QtWidgets.QWidget):
    def __init__(self, series_info):
        super().__init__()
   
        self.loader = BookLoader.BookLoader()
        self.series_info = series_info
        self.current_vol_idx = 0
        self.current_pg_idx = 0
        self.current_book_size = None
        self.current_series_size = len(series_info.volumes) if series_info != None else None
        
        self.current_pixmap = None # current shown image

        self.load_current_vol() # loads first vol of series
        
        self.setMouseTracking(True)
        self.installEventFilter(self)

        #QLabel for the image
        self.label = QtWidgets.QLabel(self)
        self.label.setAlignment(QtCore.Qt.AlignCenter) # align to center of window
        self.label.setMouseTracking(True) # allows mouse move events to be tracked across this label
        
        # hide cursor after 1.5 seconds
        self.cursor_timer = QtCore.QTimer(self)
        self.cursor_timer.setInterval(1500)
        self.cursor_timer.timeout.connect(self.hide_cursor)

        # overlay for UI
        self.overlay = QtWidgets.QWidget(self)
        self.overlay.setGeometry(0, 0, self.width(), 40)
        self.overlay.setAttribute(QtCore.Qt.WA_TransparentForMouseEvents)
        self.overlay.raise_()

        self.overlay_layout = QtWidgets.QHBoxLayout(self.overlay)
        self.page_label = QtWidgets.QLabel("0 / 0")
        self.overlay_layout.addWidget(self.page_label)

        # create layout of widget for layout instructions
        layout = QtWidgets.QVBoxLayout(self)
        layout.addWidget(self.label)

        self.show_page(self.current_pg_idx)



    def show_page(self, index):
        if 0 <= index < self.current_book_size:
            self.current_pixmap = self.loader.load_page(self.current_pg_idx)
            self._update_pixmap()
            self.page_label.setText(f"{index + 1} / {self.current_book_size}")
            self.setWindowTitle(f"Page {index + 1} / {self.current_book_size}")
            self.loader.preload(index)
    
    def resizeEvent(self, event):
        self.overlay.setGeometry(0, 0, self.width(), 40)
        self.show_page(self.current_pg_idx)
        super().resizeEvent(event)
    
    def _update_pixmap(self):
        if self.current_pixmap:
            self.label.setPixmap(
                self.current_pixmap.scaled(
                    self.label.size(),
                    QtCore.Qt.KeepAspectRatio, 
                    QtCore.Qt.SmoothTransformation
                )
            )

    def mousePressEvent(self, event):
        x = event.position().x()
        w = self.width()

        # left side screen click
        if x < w / 2:
            self.prev_page()
        # right side screen click
        else:
            self.next_page()
    
    def keyPressEvent(self, event):
        # next page
        if event.key() == QtCore.Qt.Key_Right:
            self.next_page()
        
        # prev page
        if event.key() == QtCore.Qt.Key_Left:
            self.prev_page()
        
        # full screen toggle
        if event.key() == QtCore.Qt.Key_F:
            self.toggle_fullscreen()

        # exit viewer
        if event.key() == QtCore.Qt.Key_Escape:
                self.close()
    

    def next_page(self):
        if self.current_pg_idx < self.current_book_size - 1:
            self.current_pg_idx += 1
            self.show_page(self.current_pg_idx)
        
        else:
            self.next_volume()
            
    def prev_page(self):
        if self.current_pg_idx > 0:
            self.current_pg_idx -= 1
            self.show_page(self.current_pg_idx)
        
        else:
            self.prev_volume()
        
    def load_current_vol(self):
        book = self.series_info.volumes[self.current_vol_idx]
        self.current_book_size = book.page_count
        self.loader.load_book(book)

    def next_volume(self):
        if self.current_vol_idx < self.current_series_size-1:
            self.current_vol_idx+=1
            self.current_pg_idx=0
            self.load_current_vol()
            self.show_page(self.current_pg_idx)
    
    def prev_volume(self):
        if 0 < self.current_vol_idx:
            self.current_vol_idx-=1
            self.current_pg_idx=self.series_info.volumes[self.current_vol_idx].page_count
            self.load_current_vol()
            self.show_page(self.current_pg_idx)
    
    def toggle_fullscreen(self):
        if self.isFullScreen():
            self.showNormal()
            self.show()
        
        else:
            self.showFullScreen()
        
    def hide_cursor(self):
        self.setCursor(QtCore.Qt.BlankCursor)

    def show_cursor(self):
        self.unsetCursor()

    def eventFilter(self, watched, event):
        if event.type() == QtCore.QEvent.MouseMove:
            self.show_cursor()
            self.cursor_timer.start()
        return False