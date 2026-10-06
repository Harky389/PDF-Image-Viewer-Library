from dataclasses import dataclass
from pathlib import Path

@dataclass
class BookInfo:
    author: str
    title: str
    volume: str | None
    type: str | None#"folder", "pdf", etc
    path: Path 
