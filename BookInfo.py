from dataclasses import dataclass
from pathlib import Path

@dataclass
class BookInfo:
    author: str
    title: str
    volume: str | None
    type: str #"folder", "pdf", etc
    path: Path
    page_count: int
