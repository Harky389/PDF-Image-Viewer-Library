from PySide6 import QtWidgets
import LibraryScanner as ls
from ViewerWindow import MyWidget

if __name__ =="__main__":
    import sys

    main_folder = ''
    scanner = ls.LibraryScanner()

    # scans library for requested files and stores series info
    series_info = scanner.scan_library(main_folder, author_input="", book_input="")

    # creates app object to manage GUI
    app = QtWidgets.QApplication([])

    # creates widget object and loads pages to be viewed
    # aka creates window and loads pages from reading_list
    widget = MyWidget(series_info)
    widget.resize(1920, 1080)
    widget.show()

    sys.exit(app.exec())
    