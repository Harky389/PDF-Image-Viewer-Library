from pathlib import Path
from models import BookInfo, SeriesInfo

class LibraryScanner:
    """
    Scans a library directory to locate books by author and title.

    Given the root directory of a library, this class searches for the requested
    author and book and returns the matching information needed to open the 
    book in the reader.

    Attributes:
        N/A 
    """
    @staticmethod
    def scan_library(folder: str):
        """
        Scans the entire library directory to create a list of SeriesInfo objects.

        Args:
            folder: Root directory of library

        Returns:
            A list of SeriesInfo objects representing all series found in the library.
        """

        series_list = []

        main_folder = Path(folder)

        for author in main_folder.iterdir():
            if not author.is_dir():
                continue

            for series in author.iterdir():
                if not series.is_dir():
                    continue

                series_list.append(LibraryScanner._scan_series(series))

        return series_list

    @staticmethod
    def select_book(folder: str, author_input: str, book_input: str):
        """
        Searches library for requested book.

        Args:
            folder: Root directory of library
            author_input: Name of author to search for
            book_input: Title of the book or series

        Returns:
            A SeriesInfo object if a book/series is found, 
            otherwise None
        """
        main_folder = Path(folder)
        
        author_folder = LibraryScanner._find_author_folder(author_input, main_folder)
        if not author_folder:
            return None
            
        series_folder = LibraryScanner._find_series_folder(book_input, author_folder)
        if not series_folder:
            return None

        return LibraryScanner._scan_series(series_folder)
  
    @staticmethod
    def _find_author_folder(author_input: str, main_folder: Path) -> Path|None:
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

    @staticmethod
    def _find_series_folder(book_input: str, author_folder: Path) -> Path|None:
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
        
    @staticmethod
    def _scan_series(series_folder: Path) -> SeriesInfo:
        """
        Scans series folder to create SeriesInfo object.

        Args:
            series_folder: Directory containing files related to requested series
        
        Returns:
            SeriesInfo object
        """

        if any(item.is_dir() for item in series_folder.iterdir()):
           volumes = LibraryScanner._scan_multi_volume(series_folder)

        else:
            volumes = LibraryScanner._scan_single_volume(series_folder)

        return SeriesInfo(
            series_folder.parent.name, 
            series_folder.name,
            series_folder,
            volumes[0].path,
            volumes
            
        )
    
    @staticmethod
    def _scan_multi_volume(series_folder: Path) -> list[BookInfo]:
        """
        Scans series folder to turn each individual volume into a BookINfo object.

        Args:
            series_folder: Directory containing files related to requested series

        Returns:
            List of BookInfo objects
        """
        volumes = []
        for volume in series_folder.iterdir():
            try:
                type, path = LibraryScanner._find_book_type(volume)
    
                volumes.append(BookInfo(
                    series_folder.parent.name, # author name
                    series_folder.name,
                    volume.name, 
                    type,
                    path
                ))
            except ValueError as e:
                print(f"Series Folder not found: {series_folder}. Error: {e}")

        return volumes

    @staticmethod
    def _scan_single_volume(series_folder: Path) -> list[BookInfo]:
        """
        Scans series folder to create a BookInfo object

        Args:
            series_folder: Directory containing files related to requested series
        
        Returns:
            List of BookInfo objects
        """
        volumes = []

        try:
            type, path = LibraryScanner._find_book_type(series_folder)

            volumes.append(BookInfo(
                series_folder.parent.name, # author name
                series_folder.name,
                None, 
                type,
                path
            ))
        except ValueError as e:
            print(f"Series Folder not found: {series_folder}. Error: {e}")

        return volumes

    @staticmethod
    def _find_book_type(folder: Path) -> tuple[str, Path]:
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
                return ('pdf', item) # return pdf file
            
            elif suffix in {'.webp', '.png','.jpg', '.jpeg'}:
                return ('image', folder) # return folder images live in

        raise ValueError(f"Unsupported file type: None of the files in {folder} are supported.")