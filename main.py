from PySide6.QtWidgets import QApplication
from LibraryScanner import LibraryScanner
from ViewerWindow import MyWidget
from LibraryViewer import LibraryViewer

if __name__ =="__main__":
    import sys

    main_folder = ""
    scanner = LibraryScanner()

    # scans library for requested files and stores series info
    # series_info = scanner.select_book(main_folder, author_input="", book_input="")

    book_list = scanner.scan_library(main_folder) # for libraryViewer when ready

    # creates app object to manage GUI
    app = QApplication([])

    # creates widget object and loads pages to be viewed
    # aka creates window and loads pages from reading_list
    # widget = MyWidget(series_info)

    widget = LibraryViewer(book_list)
    widget.resize(1920, 1080)
    widget.show()

    sys.exit(app.exec())
    