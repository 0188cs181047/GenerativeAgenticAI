from typing import Literal
from pydantic import BaseModel


class SearchRequest(BaseModel):
    query: str
    max_results: int = 5
    topic: Literal["general", "news", "finance"] = "general"
    include_raw_content: bool = False