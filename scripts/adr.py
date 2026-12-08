"""티켓 본문의 '근거 ADR' 절에 적힌 결정 기록 하나."""

from __future__ import annotations

import re
from dataclasses import dataclass

DOCS_REPO: str = "jyoliar-lab/ops-workflow"

# 절의 모양은 ops-workflow의 티켓 발행 도구가 박는다:
#   ### 근거 ADR
#   ```yaml
#   adrs:
#     - id: ADR-0020
#       path: docs/…/adr-0020-….md
#       sha: <커밋>
#   ```
_SECTION: re.Pattern[str] = re.compile(
    r"^### 근거 ADR[ \t]*\n(?:[ \t]*\n)*```yaml\n(.*?)\n```", re.M | re.S
)
_ENTRY: re.Pattern[str] = re.compile(
    r"^  - id: (ADR-\d+)[ \t]*\n    path: (\S+)[ \t]*\n    sha: ([0-9a-f]{7,40})[ \t]*$", re.M
)


@dataclass(frozen=True)
class Adr:
    id: str  # ADR-0020
    path: str
    sha: str  # 티켓을 발행할 때의 커밋

    @property
    def url(self) -> str:
        """발행 시점의 스냅샷을 가리킨다 — 문서 경로가 나중에 바뀌어도 링크가 깨지지 않는다."""
        return f"https://github.com/{DOCS_REPO}/blob/{self.sha}/{self.path}"


def adrs_in(body: str) -> list[Adr]:
    """본문의 '근거 ADR' 절에 적힌 ADR들. 절이 없으면 빈 목록."""
    # 본문은 CRLF로 올 수 있다
    section: re.Match[str] | None = _SECTION.search(body.replace("\r\n", "\n"))
    if section is None:
        return []
    return [Adr(id=m[1], path=m[2], sha=m[3]) for m in _ENTRY.finditer(section[1])]
