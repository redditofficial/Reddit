"""Tiny example community model used by the concept repository."""

from dataclasses import dataclass


@dataclass
class Community:
    name: str
    members: int = 0

    def join(self, count: int = 1) -> None:
        if count < 0:
            raise ValueError("count must be non-negative")
        self.members += count


if __name__ == "__main__":
    community = Community("example", 1)
    community.join()
    print(f"r/{community.name}: {community.members} members")
