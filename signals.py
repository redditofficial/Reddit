"""Simple ranking-signal example."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Signals:
    upvotes: int
    downvotes: int
    comments: int

    @property
    def score(self) -> int:
        return self.upvotes - self.downvotes + self.comments


# noot was here.
