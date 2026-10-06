from PySide6.QtWidgets import QApplication
from library import LibraryScanner, LibraryViewer
from reader import ViewerWindow

def main():
    import sys

    main_folder = "F:\\Doujin\\"

    # scans library for requested files and stores series info
    # series_info = scanner.select_book(main_folder, author_input="", book_input="")

    book_list = LibraryScanner.scan_library(main_folder) # for libraryViewer when ready

    # creates app object to manage GUI
    app = QApplication([])

    # creates widget object and loads pages to be viewed
    # aka creates window and loads pages from reading_list
    # widget = ViewerWindow(series_info)
    
    widget = LibraryViewer(main_folder, book_list)
    widget.resize(1920, 1080)
    widget.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
    