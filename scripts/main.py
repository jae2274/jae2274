#!/usr/bin/env python3
"""README의 "최근 완료한 작업" 표를 다시 쓴다.

jyoliar-lab/ops-workflow에서 완료로 닫힌 Task · Bug 중 닫힌 순서로 최근 몇 건을 골라,
README의 표식 주석 사이를 새 표와 마지막 확인 시각으로 바꾼다.

표준 라이브러리만 쓴다. 읽는 대상이 public이라 토큰 없이도 돈다.
GITHUB_TOKEN이 있으면 호출 한도를 늘리는 데만 쓴다.

    python3 scripts/main.py            # README를 고친다
    python3 scripts/main.py --dry-run  # 표만 출력한다

표에는 public 저장소의 PR만 올린다. --include-private을 주면 private 저장소의 PR도 넣는다.
"""

from __future__ import annotations

import argparse
import os
from datetime import datetime, timezone
from pathlib import Path

from pull_request import PullRequest
from recent_tickets import listed_pull_requests, recent_tickets, render, replace_block
from ticket import Ticket

README: Path = Path(__file__).resolve().parent.parent / "README.md"


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="README를 고치지 않고 표와 확인 시각만 출력한다")
    parser.add_argument(
        "--include-private",
        action="store_true",
        help="private 저장소의 PR도 표에 넣는다. 기본은 public만 — 토큰이 private을 볼 수 있어도 넣지 않는다",
    )
    args: argparse.Namespace = parser.parse_args()

    token: str | None = os.environ.get("GITHUB_TOKEN") or None
    rows: list[tuple[Ticket, list[PullRequest]]] = [
        (ticket, listed_pull_requests(ticket, token, args.include_private))
        for ticket in recent_tickets(token)
    ]
    block: str = render(rows, checked_at=datetime.now(timezone.utc))

    if args.dry_run:
        print(block)
        return

    readme: str = README.read_text(encoding="utf-8")
    README.write_text(replace_block(readme, block), encoding="utf-8")
    print("README를 갱신했다")


if __name__ == "__main__":
    main()
