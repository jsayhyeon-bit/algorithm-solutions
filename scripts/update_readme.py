"""풀이 폴더를 읽어 루트 README.md의 풀이 목록을 다시 만든다.

BaekjoonHub가 올린 `언어/플랫폼/등급/번호. 제목/` 구조를 기준으로 한다.
"""
import re
from collections import Counter
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- solutions:start -->", "<!-- solutions:end -->"
TITLE = re.compile(r"^# \[(?P<level>[^\]]+)\] (?P<title>.+) - (?P<id>\d+)\s*$")
TAGS = re.compile(r"^### (?:분류|구분)\s*\n+(.+)$", re.M)
DATE = re.compile(r"^### 제출 일자\s*\n+(\d+)년 (\d+)월 (\d+)일", re.M)


def read_problem(readme):
    text = readme.read_text(encoding="utf-8")
    head = TITLE.match(text.splitlines()[0]) if text else None
    codes = sorted(p for p in readme.parent.iterdir() if p.is_file() and p.name != "README.md")
    if not head or not codes:
        return None
    parts = readme.relative_to(ROOT).parts
    tags, date = TAGS.search(text), DATE.search(text)
    return {
        "platform": parts[1],
        "id": int(head["id"]),
        "title": head["title"],
        "level": head["level"],
        "tags": tags[1].strip().split(" > ")[-1] if tags else "",
        "date": "{}-{:0>2}-{:0>2}".format(*date.groups()) if date else "",
        "code": quote(codes[0].relative_to(ROOT).as_posix()),
    }


def cell(text):
    return text.replace("|", "\\|")


def render(problems):
    lines = [f"총 **{len(problems)}문제**", ""]
    for platform, count in Counter(p["platform"] for p in problems).most_common():
        rows = sorted((p for p in problems if p["platform"] == platform),
                      key=lambda p: (p["date"], p["id"]), reverse=True)
        lines += [f"### {platform} ({count})", "",
                  "| 번호 | 문제 (풀이 코드) | 난이도 | 분류 | 제출일 |", "|---:|---|---|---|---|"]
        lines += [f"| {p['id']} | [{cell(p['title'])}]({p['code']}) | {p['level']} | {cell(p['tags'])} | {p['date']} |"
                  for p in rows]
        lines.append("")
    return "\n".join(lines)


def main():
    found = (read_problem(p) for p in ROOT.glob("*/*/**/README.md"))
    problems = [p for p in found if p]
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    before, rest = text.split(START, 1)
    after = rest.split(END, 1)[1]
    readme.write_text(f"{before}{START}\n{render(problems)}{END}{after}", encoding="utf-8", newline="\n")
    print(f"{len(problems)} problems")


if __name__ == "__main__":
    main()
