from dataclasses import dataclass, field
from pathlib import Path
import BookInfo as bi

@dataclass
class SeriesInfo:
    author: str
    title: str
    path: Path
    cover_path: Path 
    volumes: list[bi.BookInfo] = field(default_factory=list)
    