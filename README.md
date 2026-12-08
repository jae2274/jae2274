# 이재호

서비스 개발부터 인프라 운영까지 경험한 DevOps 엔지니어입니다.\
라즈베리파이 8대로 HA Kubernetes 홈랩을 운영하고, 그 위에서 개인 프로젝트 커리어허브를 서비스합니다.

## 커리어허브

여러 채용 사이트의 공고를 수집해 한곳에서 보여 주는 서비스입니다.\
Go로 개발했고, AWS EKS에서 운영하다가 홈랩 Kubernetes로 옮겼습니다.

- 서비스: https://careerhub.jyo-liar.com/
- 저장소: https://github.com/jyoliar-careerhub

## 작업 도구

커리어허브 개발과 홈랩 운영에 쓰는 결정 기록, 작업 티켓, AI agent 하네스를 모아 둔 곳입니다.\
결정의 이유는 ADR로 남기고, 모든 작업은 티켓으로 추적합니다.

- 저장소: https://github.com/jyoliar-lab

### 작업 현황

최근에 완료한 작업(Task · Bug)입니다.\
비공개 저장소의 PR은 공개 대상에서 제외됩니다.\
매일 06:00(KST)경 자동으로 갱신됩니다.

<!-- recent-tickets:start -->
| 완료 | 작업 | PR | 결정 기록 |
|---|---|---|---|
| 2026-12-03 | [posting-provider: gRPC proto 사본 제거 — posting·review 계약 모듈 결합](https://github.com/jyoliar-lab/ops-workflow/issues/35) | [jyoliar-k8s#82](https://github.com/jyoliar-careerhub/jyoliar-k8s/pull/82) | [ADR-0020](https://github.com/jyoliar-lab/ops-workflow/blob/96b9a6f76c27bda5b29996a055fada0e33032d5d/docs/careerhub/adr/adr-0020-contract-source-in-provider-repo.md)<br><sub>상위: [ADR-0019](https://github.com/jyoliar-lab/ops-workflow/blob/96b9a6f76c27bda5b29996a055fada0e33032d5d/docs/careerhub/adr/adr-0019-publish-contract-agreement-before-implementation.md)</sub> |
| 2026-12-03 | [review-crawler: gRPC proto 사본 제거 — review 계약 모듈 결합](https://github.com/jyoliar-lab/ops-workflow/issues/37) | [jyoliar-k8s#81](https://github.com/jyoliar-careerhub/jyoliar-k8s/pull/81) | [ADR-0020](https://github.com/jyoliar-lab/ops-workflow/blob/96b9a6f76c27bda5b29996a055fada0e33032d5d/docs/careerhub/adr/adr-0020-contract-source-in-provider-repo.md)<br><sub>상위: [ADR-0019](https://github.com/jyoliar-lab/ops-workflow/blob/96b9a6f76c27bda5b29996a055fada0e33032d5d/docs/careerhub/adr/adr-0019-publish-contract-agreement-before-implementation.md)</sub> |
| 2026-12-03 | [posting-skillscanner: gRPC proto 사본 제거 — posting 계약 모듈 결합](https://github.com/jyoliar-lab/ops-workflow/issues/36) | [careerhub-posting-skillscanner#1](https://github.com/jyoliar-careerhub/careerhub-posting-skillscanner/pull/1)<br>[jyoliar-k8s#80](https://github.com/jyoliar-careerhub/jyoliar-k8s/pull/80) | [ADR-0020](https://github.com/jyoliar-lab/ops-workflow/blob/96b9a6f76c27bda5b29996a055fada0e33032d5d/docs/careerhub/adr/adr-0020-contract-source-in-provider-repo.md)<br><sub>상위: [ADR-0019](https://github.com/jyoliar-lab/ops-workflow/blob/96b9a6f76c27bda5b29996a055fada0e33032d5d/docs/careerhub/adr/adr-0019-publish-contract-agreement-before-implementation.md)</sub> |
| 2026-12-03 | [하네스 AWS 읽기 통로 — aws login 프로필 주입 · 규약 문구 · 로그인 세션 권한 확인 (op…](https://github.com/jyoliar-lab/ops-workflow/issues/179) | [ops-workflow#180](https://github.com/jyoliar-lab/ops-workflow/pull/180)<br>[ticket-engineer#4](https://github.com/jyoliar-lab/ticket-engineer/pull/4) |  |
| 2026-12-03 | [AWS 콘솔: agent 전용 IAM user의 비밀번호 · MFA 설정, 로컬 AWS CLI 갱신 (사람…](https://github.com/jyoliar-lab/ops-workflow/issues/177) |  |  |
| 2026-12-03 | [agent 전용 IAM user · 읽기 전용 정책(ViewOnlyAccess + 비용 조회) 선언, RE…](https://github.com/jyoliar-lab/ops-workflow/issues/178) | [jyoliar-platform-terraform#24](https://github.com/jyoliar-careerhub/jyoliar-platform-terraform/pull/24) |  |
| 2026-12-02 | [careerhub-web stg 배포 — base 신설·stg overlay·앱 라우트](https://github.com/jyoliar-lab/ops-workflow/issues/172) | [jyoliar-k8s#78](https://github.com/jyoliar-careerhub/jyoliar-k8s/pull/78)<br>[jyoliar-k8s#79](https://github.com/jyoliar-careerhub/jyoliar-k8s/pull/79) |  |
| 2026-11-13 | [stg 백엔드 apps — base의 신 세대(OIDC) 전환과 stg overlay](https://github.com/jyoliar-lab/ops-workflow/issues/171) | [jyoliar-k8s#77](https://github.com/jyoliar-careerhub/jyoliar-k8s/pull/77) |  |
| 2026-11-13 | [stg secrets와 Zitadel — 전용 인스턴스 배치와 구성 선언](https://github.com/jyoliar-lab/ops-workflow/issues/170) | [jyoliar-k8s#75](https://github.com/jyoliar-careerhub/jyoliar-k8s/pull/75)<br>[jyoliar-k8s#76](https://github.com/jyoliar-careerhub/jyoliar-k8s/pull/76) |  |
| 2026-11-13 | [Zitadel 구성 선언을 base로 — 환경값은 overlay patch 파일로](https://github.com/jyoliar-lab/ops-workflow/issues/174) | [jyoliar-k8s#74](https://github.com/jyoliar-careerhub/jyoliar-k8s/pull/74) |  |
<!-- recent-tickets:end -->

전체 현황은 [GitHub Projects](https://github.com/orgs/jyoliar-lab/projects/1/views/3)에서 볼 수 있습니다.

[![갱신 상태](https://github.com/jae2274/jae2274/actions/workflows/recent-tickets.yml/badge.svg)](https://github.com/jae2274/jae2274/actions/workflows/recent-tickets.yml)
