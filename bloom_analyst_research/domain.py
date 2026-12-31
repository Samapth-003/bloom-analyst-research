from collections import Counter

from pydantic import Field

from .runtime import BaseRecord, Short


class Record(BaseRecord):
    author: Short
    title: str = Field(min_length=1, max_length=240)
    abstract: str = Field(min_length=1)
    tags: list[Short] = Field(min_length=1, max_length=12)


def analyze(rows):
    return dict(
        authors=dict(Counter(r.author for r in rows)),
        topics=dict(Counter(tag.casefold() for r in rows for tag in set(r.tags))),
        companies=dict(Counter(r.entity for r in rows)),
    )
