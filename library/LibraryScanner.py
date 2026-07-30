from pathlib import Path
from BookInfo import BookInfo
from SeriesInfo import SeriesInfo
import fitz # used to open pdfs

class LibraryScanner:
    """
    Scans a library directory to locate books by author and title.

    Given the root directory of a library, this class searches for the requested
    author and book and returns the matching information needed to open the 
    book in the reader.

    Attributes:
        N/A 
    """

    def scan_library(self, main_folder: str):
        series_list = []

        main_folder = Path(main_folder)

        for author in main_folder.iterdir():
            if not author.is_dir():
                continue

            for series in author.iterdir():
                if not series.is_dir():
                    continue

                series_list.append(self._scan_series(series))

        return series_list

    def select_book(self, main_folder: str, author_input: str, book_input: str):
        """
        Searches library for requested book.

        Args:
            main_folder: Root directory of library
            author_input: Name of author to search for
            book_input: Title of the book or series

        Returns:
            A SeriesInfo object if a book/series is found, 
            otherwise None
        """
        main_folder = Path(main_folder)
        
        author_folder = self._find_author_folder(author_input, main_folder)
        if not author_folder:
            return None
            
        series_folder = self._find_series_folder(book_input, author_folder)
        if not series_folder:
            return None

        return self._scan_series(series_folder)
  
    def _find_author_folder(self, author_input: str, main_folder: Path) -> Path|None:
        """
        Searches root directory for author folder.

        Args:
            author_input: Name of author to search for
            main_folder: Root directory of library
        
        Returns:
            Path object to found author's folder. 
            Otherwise None.
        """
        for author_folder in main_folder.iterdir():
            if author_input  in author_folder.name:
                return author_folder
        return None

    def _find_series_folder(self, book_input: str, author_folder: Path) -> Path|None:
        """
        Searches author's folder for series folder.

        Args:
            book_input: Title of the series/book to search for
            author_folder: Directory containing series by associated author
        
        Returns:
            Path object to found series folder. 
            Otherwise None
        """
        for book_folder in author_folder.iterdir():
            if book_input in book_folder.name:
                return book_folder
        return None
        
    def _scan_series(self, series_folder: Path) -> SeriesInfo:
        """
        Scans series folder to create SeriesInfo object.

        Args:
            series_folder: Directory containing files related to requested series
        
        Returns:
            SeriesInfo object
        """
        if any(item.is_dir() for item in series_folder.iterdir()):
           volumes = self._scan_multi_volume(series_folder)

        else:
            volumes = self._scan_single_volume(series_folder)

        return SeriesInfo(
            series_folder.parent.name, 
            series_folder.name,
            series_folder,
            volumes[0].path,
            volumes
            
        )
    
    def _scan_multi_volume(self, series_folder: Path) -> list[BookInfo]:
        """
        Scans series folder to turn each individual volume into a BookINfo object.

        Args:
            series_folder: Directory containing files related to requested series

        Returns:
            List of BookInfo objects
        """
        volumes = []
        for volume in series_folder.iterdir():

            type, path = self._find_book_type(volume)

            volumes.append(BookInfo(
                series_folder.parent.name, # author name
                series_folder.name,
                volume.name, 
                type,
                path
            ))

        return volumes

    def _scan_single_volume(self, series_folder: Path) -> list[BookInfo]:
        """
        Scans series folder to create a BookInfo object

        Args:
            series_folder: Directory containing files related to requested series
        
        Returns:
            List of BookInfo objects
        """
        volumes = []

        type, path = self._find_book_type(series_folder)

        volumes.append(BookInfo(
            series_folder.parent.name, # author name
            series_folder.name,
            None, 
            type,
            path
        ))

        return volumes
    
    def _find_book_type(self, folder: Path) -> tuple[str|None, Path|None]:
        """
        Determines the book type based on files in given folder.

        Args:
            folder: Directory containing files for a book

        Returns:
            A tuple containing the book type and corresponding path.
            Otherwise (None, None) if no supported files found.
        """
        for item in folder.iterdir():
            if not item.is_file():
                continue

            suffix = item.suffix.lower()

            if suffix == '.pdf':
                return 'pdf', item # return pdf file
            
            elif suffix in {'.webp', '.png','.jpg', '.jpeg'}:
                return 'image', folder # return folder images live in

        return None, None