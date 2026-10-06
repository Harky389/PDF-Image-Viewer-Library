from dataclasses import dataclass, field
from pathlib import Path
from .book_info import BookInfo

@dataclass
class SeriesInfo:
    author: str
    title: str
    path: Path
    cover_path: Path | None
    volumes: list[BookInfo] = field(default_factory=list) 
    