from models import BookInfo
from PySide6.QtGui import QPixmap, QImage
import fitz

class CoverLoader:
    
    def load_cover(book: BookInfo) -> QPixmap:
        print(book.path)
        
        if book.type == 'pdf':
            pix = fitz.open(book.path)[0].get_pixmap()
            image = QImage(
                        pix.samples,
                        pix.width, 
                        pix.height,
                        pix.stride, 
                        QImage.Format_RGB888
                    )
            return QPixmap.fromImage(image)

        else:
            page = sorted(book.path.iterdir())[0]
            
            return QPixmap(str(page))
                    
