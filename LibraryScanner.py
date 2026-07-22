import pathlib
import BookInfo
import SeriesInfo
import fitz

class LibraryScanner:

    def scan_library(self, main_folder, author_input, book_input):
        main_folder = pathlib.Path(main_folder)
        
        author_folder = self.find_author_folder(author_input, main_folder)
        if not author_folder:
            return None
            
        series_folder = self.find_series_folder(book_input, author_folder)
        if not series_folder:
            return None

        return self.scan_series(series_folder)
        
    def find_author_folder(self, author_input, main_folder):
        for author_folder in main_folder.iterdir():
            if author_input  in author_folder.name:
                return author_folder
        return None

    def find_series_folder(self, book_input, author_folder):
        for book_folder in author_folder.iterdir():
            if book_input in book_folder.name:
                return book_folder
        return None
        
    def scan_series(self, series_folder):
        if any(item.is_dir() for item in series_folder.iterdir()):
           volumes = self.scan_multi_volume(series_folder)

        else:
            volumes = self.scan_single_volume(series_folder)

        return SeriesInfo.SeriesInfo(
            series_folder.parent.name, 
            series_folder.name,
            series_folder,
            volumes
        )
    
    def scan_multi_volume(self, series_folder):
        volumes = []
        for volume in series_folder.iterdir():

            type, path = self.find_book_type(volume)
            pages = self.get_page_count(type, path)

            volumes.append(BookInfo.BookInfo(
                series_folder.parent.name,
                series_folder.name,
                volume.name, 
                type,
                path,
                pages
            ))

        return volumes

    
    def scan_single_volume(self, series_folder):
        volumes = []

        type, path = self.find_book_type(series_folder)
        pages = self.get_page_count(type, path)

        volumes.append(BookInfo.BookInfo(
            series_folder.parent.name, 
            series_folder.name,
            None, 
            type,
            path,
            pages
        ))

        return volumes
    
    def find_book_type(self, folder):
        for item in folder.iterdir():
            if not item.is_file():
                continue

            suffix = item.suffix.lower()

            if suffix == '.pdf':
                return 'pdf', item # return pdf file
            
            elif suffix in {'.webp', '.png','.jpg', '.jpeg'}:
                return 'image', folder # return folder images live in

        return None, None
    
    def get_page_count(self, type, path):
        if type == 'pdf':
            self.doc = fitz.open(str(path))
            return self.doc.page_count

        else:
            return len(
                list(path.iterdir())
            )
        