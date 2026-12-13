#!/usr/bin/env bash
# Push the dashboard to GitHub and turn on GitHub Pages.
# Run after the repository exists:  ./scripts/publish.sh
set -euo pipefail

REPO="soojeong0728-stack/hamoby-dashboard"
BRANCH="main"

cd "$(dirname "$0")/.."

echo "== 1/5 build =="
python3 scripts/build.py

echo "== 2/5 commit =="
git add -A
if git diff --cached --quiet; then
  echo "no changes to commit"
else
  git -c commit.gpgsign=false commit -m "chore: rebuild dashboard from data"
fi

echo "== 3/5 remote =="
if git remote get-url origin >/dev/null 2>&1; then
  git remote set-url origin "https://github.com/${REPO}.git"
else
  git remote add origin "https://github.com/${REPO}.git"
fi

echo "== 4/5 push =="
if ! gh repo view "$REPO" >/dev/null 2>&1; then
  echo "!! 저장소 $REPO 가 아직 없습니다."
  echo "   https://github.com/new?name=hamoby-dashboard&visibility=public 에서 빈 저장소를 만든 뒤 다시 실행하세요."
  exit 2
fi
git push -u origin "$BRANCH"

echo "== 5/5 GitHub Pages =="
if gh api "repos/${REPO}/pages" >/dev/null 2>&1; then
  echo "Pages 는 이미 켜져 있습니다."
else
  gh api -X POST "repos/${REPO}/pages" \
    -f build_type=legacy \
    -f "source[branch]=${BRANCH}" \
    -f "source[path]=/"
fi
gh api "repos/${REPO}/pages" --jq '(.html_url // "-"), ("status: " + (.status // "unknown"))'
