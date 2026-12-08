#!/usr/bin/env python3
"""README의 "최근 완료한 작업" 표를 다시 쓴다.

jyoliar-lab/ops-workflow에서 완료로 닫힌 Task · Bug 중 닫힌 순서로 최근 몇 건을 골라,
README의 표식 주석 사이를 새 표로 바꾼다.

표준 라이브러리만 쓴다. 읽는 대상이 public이라 토큰 없이도 돈다.
GITHUB_TOKEN이 있으면 호출 한도를 늘리는 데만 쓴다.
표에 올릴 건수는 RECENT_TICKETS_LIMIT(기본 3),
작업 칸의 제목 길이는 RECENT_TICKETS_TITLE_MAX(기본 40)로 바꾼다.

    python3 scripts/main.py            # README를 고친다
    python3 scripts/main.py --dry-run  # 표만 출력한다

표에는 public 저장소의 PR만 올린다. --include-private을 주면 private 저장소의 PR도 넣는다.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from adr import Adr
from pull_request import PullRequest
from recent_tickets import (
    DEFAULT_LIMIT, DEFAULT_TITLE_MAX, MAX_LIMIT, MAX_TITLE_MAX, MIN_TITLE_MAX,
    grounding_adrs, listed_pull_requests, recent_tickets, render, replace_block,
)
from ticket import Ticket

README: Path = Path(__file__).resolve().parent.parent / "README.md"


def int_from_env(name: str, default: int, low: int, high: int) -> int:
    """환경 변수의 정수. 비었으면 기본값을 쓰고, 범위 밖이거나 정수가 아니면 멈춘다.

    워크플로는 저장소 변수(Settings → Variables)를 환경 변수로 넘긴다 — 커밋 없이 표의 모양을 바꾼다.
    """
    raw: str = os.environ.get(name, "").strip()
    if not raw:
        return default
    if not raw.isdigit() or not low <= int(raw) <= high:
        raise SystemExit(f"{name}은(는) {low}~{high}의 정수여야 한다: {raw!r}")
    return int(raw)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="README를 고치지 않고 표만 출력한다")
    parser.add_argument(
        "--include-private",
        action="store_true",
        help="private 저장소의 PR도 표에 넣는다. 기본은 public만 — 토큰이 private을 볼 수 있어도 넣지 않는다",
    )
    args: argparse.Namespace = parser.parse_args()

    token: str | None = os.environ.get("GITHUB_TOKEN") or None
    limit: int = int_from_env("RECENT_TICKETS_LIMIT", DEFAULT_LIMIT, 1, MAX_LIMIT)
    title_max: int = int_from_env(
        "RECENT_TICKETS_TITLE_MAX", DEFAULT_TITLE_MAX, MIN_TITLE_MAX, MAX_TITLE_MAX
    )
    rows: list[tuple[Ticket, tuple[list[Adr], list[Adr]], list[PullRequest]]] = [
        (ticket, grounding_adrs(ticket, token), listed_pull_requests(ticket, token, args.include_private))
        for ticket in recent_tickets(token, limit)
    ]
    table: str = render(rows, title_max)

    if args.dry_run:
        print(table)
        return

    before: str = README.read_text(encoding="utf-8")
    after: str = replace_block(before, table)
    if after == before:
        print("바뀐 것이 없다")
        return
    README.write_text(after, encoding="utf-8")
    print("README를 갱신했다")


if __name__ == "__main__":
    main()
