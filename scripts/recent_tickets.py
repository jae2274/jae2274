"""최근 완료한 티켓을 읽어 오고, 표로 그리고, README의 구간을 바꾸는 함수들."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from typing import Any

from adr import Adr, adrs_in
from pull_request import PullRequest
from ticket import Ticket

API: str = "https://api.github.com"
TICKET_REPO: str = "jyoliar-lab/ops-workflow"

DEFAULT_LIMIT: int = 3  # 표에 올리는 티켓 수. RECENT_TICKETS_LIMIT으로 바꾼다
MAX_LIMIT: int = 20
PAGE_SIZE: int = 10  # 응답이 본문 전체를 담아 무겁다. 작게 받고 필요할 때만 넘긴다
MAX_PAGES: int = 30  # 멈출 조건이 끝내 안 채워질 때의 안전판
DEFAULT_TITLE_MAX: int = 40  # 표의 작업 칸에서 제목을 자르는 길이. RECENT_TICKETS_TITLE_MAX로 바꾼다
MIN_TITLE_MAX: int = 10
MAX_TITLE_MAX: int = 100
MAX_ANCESTORS: int = 8  # GitHub의 sub-issue 계층 상한

KST: timezone = timezone(timedelta(hours=9))
MARK_START: str = "<!-- recent-tickets:start -->"
MARK_END: str = "<!-- recent-tickets:end -->"


def get_json(path: str, token: str | None, missing_ok: bool = False) -> Any:
    """missing_ok이면 404를 None으로 돌려준다 — 없는 것이 정상일 수 있는 조회에 쓴다."""
    headers: dict[str, str] = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "profile-readme-updater",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(f"{API}{path}", headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if missing_ok and error.code == 404:
            return None
        raise SystemExit(f"GitHub API {error.code}: {path}") from error


def recent_tickets(token: str | None, limit: int) -> list[Ticket]:
    """닫힌 순서로 최근 limit건.

    API는 닫힌 시각으로 정렬해 주지 않으므로 갱신순으로 받아 직접 정렬한다.
    이슈가 닫히면 updated_at도 그때 바뀌므로 언제나 updated_at >= closed_at이다.
    따라서 limit번째 후보가 지금까지 받은 것 중 가장 오래된 updated_at 이후에 닫혔다면,
    아직 받지 않은 이슈는 모두 그보다 먼저 닫힌 것이라 더 받을 필요가 없다.
    """
    listed: list[Ticket] = []
    saw_type: bool = False

    for page in range(1, MAX_PAGES + 1):
        raw_page: list[dict[str, Any]] = get_json(
            f"/repos/{TICKET_REPO}/issues?state=closed&sort=updated&direction=desc"
            f"&per_page={PAGE_SIZE}&page={page}",
            token,
        )
        tickets: list[Ticket] = [Ticket.from_api(raw) for raw in raw_page]
        saw_type = saw_type or any(ticket.type_name for ticket in tickets)

        listed.extend(ticket for ticket in tickets if ticket.is_listed())
        listed.sort(key=lambda ticket: ticket.closed_at, reverse=True)

        if len(tickets) < PAGE_SIZE:
            break  # 마지막 페이지
        oldest_update: datetime = tickets[-1].updated_at
        if len(listed) >= limit and listed[limit - 1].closed_at >= oldest_update:
            break
    else:
        raise SystemExit(f"{MAX_PAGES}페이지를 받고도 최근 {limit}건을 확정하지 못했다")

    if not saw_type:
        raise SystemExit("응답에 Issue Type이 없다 — 타입으로 거를 수 없어 중단한다")
    if not listed:
        raise SystemExit("표에 올릴 티켓이 없다 — 빈 표를 쓰지 않고 중단한다")
    return listed[:limit]


def listed_pull_requests(
    ticket: Ticket, token: str | None, include_private: bool
) -> list[PullRequest]:
    """티켓을 참조한 PR 중 표에 올릴 것. 무엇을 올리는지는 PullRequest.is_listed가 정한다."""
    found: set[PullRequest] = set()
    page: int = 1
    while True:
        events: list[dict[str, Any]] = get_json(
            f"/repos/{TICKET_REPO}/issues/{ticket.number}/timeline?per_page=100&page={page}",
            token,
        )
        for event in events:
            if event.get("event") != "cross-referenced":
                continue
            source: dict[str, Any] = event["source"]["issue"]
            if "pull_request" not in source:
                continue  # 이슈끼리의 언급
            pull_request: PullRequest = PullRequest.from_api(source)
            if pull_request.is_listed(include_private):
                found.add(pull_request)
        if len(events) < 100:
            return sorted(found)
        page += 1


def grounding_adrs(ticket: Ticket, token: str | None) -> list[Adr]:
    """티켓의 근거 ADR. 티켓 본문에 없으면 부모를 타고 올라가 처음 만나는 것을 쓴다.

    가장 가까운 것에서 멈춘다. 더 위 조상의 ADR은 적지 않는다 — 조상은 여러 결정을 묶으므로
    그 ADR이 이 작업의 근거라는 보장이 없고, 티켓의 위아래를 ADR의 위아래로 읽히게 한다.
    어디에도 없으면 빈 목록이다.
    """
    found: list[Adr] = adrs_in(ticket.body)
    number: int = ticket.number
    for _ in range(MAX_ANCESTORS):
        if found:
            break
        parent: dict[str, Any] | None = get_json(
            f"/repos/{TICKET_REPO}/issues/{number}/parent", token, missing_ok=True
        )
        if parent is None:
            break  # 최상위 티켓
        found = adrs_in(parent.get("body") or "")
        number = parent["number"]
    return found


def cell(text: str) -> str:
    """표의 칸과 링크 문법을 깨는 글자를 막는다."""
    return text.replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def shorten(title: str, title_max: int) -> str:
    return title if len(title) <= title_max else title[: title_max - 1].rstrip() + "…"


def render(
    rows: list[tuple[Ticket, list[Adr], list[PullRequest]]], title_max: int
) -> str:
    lines: list[str] = ["| 완료 | 작업 | PR | 결정 기록 |", "|---|---|---|---|"]
    for ticket, adrs, pulls in rows:
        closed: str = ticket.closed_at.astimezone(KST).strftime("%Y-%m-%d")
        work: str = f"[{cell(shorten(ticket.title, title_max))}]({ticket.url})"
        prs: str = "<br>".join(f"[{pull.label}]({pull.url})" for pull in pulls)
        decisions: str = "<br>".join(f"[{adr.id}]({adr.url})" for adr in adrs)
        lines.append(f"| {closed} | {work} | {prs} | {decisions} |")
    return "\n".join(lines)


def replace_block(readme: str, table: str) -> str:
    if readme.count(MARK_START) != 1 or readme.count(MARK_END) != 1:
        raise SystemExit(f"README에 표식 주석이 하나씩 있어야 한다: {MARK_START} … {MARK_END}")
    head, rest = readme.split(MARK_START)
    _, tail = rest.split(MARK_END)
    return f"{head}{MARK_START}\n{table}\n{MARK_END}{tail}"
