# @_hamoby 인스타그램 분석 · 성장 대시보드

해모비(@_hamoby)의 인스타그램 성과를 한 화면에서 보고, 경쟁·벤치마크 계정과 비교해
"지금 당장 무엇을 고칠지"까지 이어지도록 만든 정적 대시보드입니다.

- **기준일**: 2026-12-14 (Asia/Seoul)
- **데이터 기간**: 최근 30일 — 인스타그램 계정 인사이트
- **화면 구성**: 개요·KPI / 콘텐츠 분석 / 경쟁계정 분석 / 비교분석 / 실행 체크리스트
- **언어**: 한국어, 모바일·PC 대응

## 바로 보기

- GitHub Pages(활성화된 경우): `https://soojeong0728-stack.github.io/hamoby-dashboard/`
- 로컬에서 열기

```bash
# index.html을 더블클릭해도 열립니다(데이터 스냅샷이 내장됨).
# JSON을 고친 뒤 화면에 바로 반영하려면 로컬 서버로 엽니다.
python3 -m http.server 8080
# → http://localhost:8080
```

## 구조

```
index.html                  화면 (build 결과물 · 커밋 대상)
src/index.template.html     화면 원본 (수정은 여기서)
data/dashboard-data.json    모든 수치의 단일 출처 ★
scripts/build.py            template + JSON → index.html
.nojekyll                   GitHub Pages가 파일을 그대로 서빙하도록
```

### 수정 → 반영 순서

```bash
# 1) data/dashboard-data.json 만 고친다
# 2) 빌드해서 index.html의 오프라인 스냅샷까지 갱신한다
python3 scripts/build.py
# 3) 커밋·푸시 (Pages가 자동 재배포)
```

`index.html`은 실행 시 `data/dashboard-data.json`을 `fetch`합니다.
파일을 직접 열어 `file://`로 볼 때는 브라우저가 fetch를 막기 때문에,
빌드 시 같은 JSON을 `window.__HAMOBY_FALLBACK__`으로 내장해 두어 화면이 그대로 뜹니다.
(자동화로 JSON만 갱신하는 경우에는 `python3 scripts/build.py`를 한 번 돌려 주세요.)

## 데이터 신뢰 기준

| 구분 | 출처 | 비고 |
| --- | --- | --- |
| 계정·콘텐츠·광고 | 인스타그램 앱 인사이트 (2026-12-14) | 사용자 확보 수치를 그대로 반영 |
| 내 프로필 | instagram.com/_hamoby 공개 화면 | 팔로워 3.5만 · 팔로잉 235 · 게시물 136 · 인증 |
| 경쟁·벤치마크 프로필 | 각 계정 공개 프로필 (2026-12-14) | 팔로워·팔로잉·게시물·바이오·링크·하이라이트·최근 12개 형식 |
| 공구 건수·카테고리 | 인공·공구픽·공구잇·맘캘린더 등 공개 집계 | 표기 값 인용, 없으면 `미확인` |
| 게시물 좋아요·댓글 | 공개된 값만 | 비노출 계정은 `미확인`으로 둠 |

- 추정치를 채우지 않았습니다. 확인되지 않은 항목은 화면에서 `미확인`으로 보입니다.
- 광고 캠페인 개별 합계는 반올림 때문에 총계와 소액 차이가 있습니다(지출 ₩1,658 / 방문 5회).

## 분석 대상 계정

**유사 경쟁계정 5곳** — @myong.mommy · @ninimom_talk · @yunseo.rang · @woni_may · @dduddi_0508

**벤치마크·지향 계정 6곳** — @bonheur_0926 · @dudung_love · @bok_dragon_ · @bebe_loah · @offyou_haus · @xiooxoi

각 계정의 팔로워·게시물, 바이오 포지셔닝, 링크 인 바이오 방식, 하이라이트 구성,
최근 12개 게시물의 릴스/사진 비율, 공구 운영 방식, 훅·CTA 문장을 카드로 정리했습니다.

## 계정 안전 원칙 (고정 제약)

`@_hamoby`는 **'댓글 키워드 → DM 링크' 방식을 쓰지 않습니다.** 누락이 아니라 계정 보호를 위한 의도적 결정입니다.

- 과거 해당 문구·영상 사용으로 Meta가 스팸으로 처리 → 게시물 2개 삭제 · 광고 제한.
- Meta 직원 통화 안내: 한 번 걸리면 **1년간 계정을 주시**하며, 경고 후 같은 행동을 반복하면 **계정 영구 비활성화 가능성**이 있음.
- 그래서 경쟁ㆍ갭 분석ㆍ체크리스트에서 이 방식을 '도입 권장'으로 쓰지 않습니다. 대체 전환 동선은 ① 스토리 링크 스티커 ·'12월 공구 일정' 하이라이트 고정 ② 프로필 링크(`inpk.link/hamoby`) 직접 안내 + 저장·공유 유도 ③ 키워드 강요 없는 공감·질문형 소통입니다.
- 이 원칙을 적어 둔 곳: `meta.dataNotes`, `comparison`(유사·벤치마크), `insights`, `actions.a1`, `automation.notes`.

## 실행 체크리스트

`actions[]` 14개 항목(오늘 4 · 이번 주 6 · 이번 달 3 · 다음 달 1).
체크 상태는 브라우저 `localStorage`(`hamoby-actions-v1`)에 저장되며 서버로 보내지 않습니다.

## 자동 트래킹으로 확장하기

1. **지금**: 인사이트 화면 수치를 `data/dashboard-data.json`에 갱신 (`meta.generatedAt` 변경).
2. **반자동**: 매주 월요일 인사이트 요약을 JSON에 기록하는 정기 작업 등록.
3. **완전 자동**: 인스타그램 비즈니스 계정 + Meta 앱 토큰 → Graph API 수집 → JSON 기록 → Pages 재배포.

필드별 수집원은 대시보드의 **실행 체크리스트 → 자동화로 넘어가는 길** 표에 정리되어 있습니다.

## 만든 방식

`index.html`은 Chart.js(CDN)·Pretendard(CDN)만 사용하는 단일 페이지입니다.
프레임워크·빌드 도구 없이 `src/index.template.html` + `scripts/build.py`로 생성됩니다.

## Pages 활성화 상태 메모 (2026-12-14)

Pickle의 GitHub 연결 토큰에는 Pages API 권한이 없어 `POST /repos/{owner}/{repo}/pages`가 403으로 거부되었습니다.
따라서 Pages는 **저장소 설정에서 직접 켜야 합니다**:

1. https://github.com/soojeong0728-stack/hamoby-dashboard/settings/pages
2. Source: **Deploy from a branch** → Branch: **main** / **/(root)** → **Save**
3. 1~2분 뒤 https://soojeong0728-stack.github.io/hamoby-dashboard/ 에서 열립니다.

워크플로로 배포하려면 `docs/pages-workflow.yml`을 `.github/workflows/pages.yml`로 옮기고,
GitHub 앱 또는 토큰에 `workflows` 권한을 먼저 부여해야 합니다(현재는 push가 거부됩니다).
