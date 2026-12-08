"""ops-workflow의 닫힌 이슈 하나."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any

TICKET_TYPES: frozenset[str] = frozenset({"Task", "Bug"})
EXCLUDE_LABEL: str = "no-profile"


@dataclass(frozen=True)
class Ticket:
    number: int
    title: str
    url: str
    body: str
    type_name: str | None
    state_reason: str | None
    labels: frozenset[str]
    closed_at: datetime
    updated_at: datetime
    is_pull_request: bool

    @staticmethod
    def from_api(raw: dict[str, Any]) -> Ticket:
        issue_type: dict[str, Any] | None = raw.get("type")
        return Ticket(
            number=raw["number"],
            title=raw["title"],
            url=raw["html_url"],
            body=raw.get("body") or "",
            type_name=issue_type["name"] if issue_type else None,
            state_reason=raw.get("state_reason"),
            labels=frozenset(label["name"] for label in raw["labels"]),
            closed_at=datetime.fromisoformat(raw["closed_at"]),
            updated_at=datetime.fromisoformat(raw["updated_at"]),
            # 이슈 목록 API는 PR도 이슈로 돌려준다. 이 키가 있으면 PR이다
            is_pull_request="pull_request" in raw,
        )

    def is_listed(self) -> bool:
        """표에 올릴 티켓인가 — 완료로 닫힌 Task · Bug이고 제외 라벨이 없다."""
        return (
            not self.is_pull_request
            and self.type_name in TICKET_TYPES
            and self.state_reason == "completed"
            and EXCLUDE_LABEL not in self.labels
        )
