"""티켓을 참조한 PR 하나."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, order=True)
class PullRequest:
    repo: str  # owner/name
    number: int
    url: str
    is_merged: bool
    is_private: bool  # private 저장소의 PR인가

    @staticmethod
    def from_api(source: dict[str, Any]) -> PullRequest:
        """타임라인 cross-referenced 사건의 source.issue에서 만든다. PR인 것만 넘긴다."""
        return PullRequest(
            repo=source["repository"]["full_name"],
            number=source["number"],
            url=source["html_url"],
            is_merged=bool(source["pull_request"].get("merged_at")),
            is_private=source["repository"]["private"],
        )

    def is_listed(self, include_private: bool) -> bool:
        """표에 올릴 PR인가 — 머지됐고, private 저장소의 것은 include_private일 때만.

        토큰이 무엇을 볼 수 있는지에 기대지 않고 여기서 거른다. 익명 호출에서는 private PR이
        응답에 아예 나오지 않지만, private을 볼 수 있는 토큰으로 돌리면 응답에 들어온다.
        """
        return self.is_merged and (include_private or not self.is_private)

    @property
    def label(self) -> str:
        return f"{self.repo.split('/')[1]}#{self.number}"
