#!/usr/bin/env python3
"""README.md 목차를 폴더 구조에서 생성한다.

  python3 scripts/build_readme.py          # README.md 갱신
  python3 scripts/build_readme.py --check  # 깨진 내부 링크/이미지만 검사

이미 README에 있던 글은 기존 순서를 유지하고, 새 글은 각 섹션 끝에 추가된다.
"""
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
SECTIONS = [
    ("language/java", "Java"), ("language/c++", "C++"),
    ("algorithm", "알고리즘"), ("data-structure", "자료구조"),
    ("spring/core", "Spring Core"), ("spring/mvc", "Spring MVC"),
    ("spring/jpa", "JPA"), ("spring/security", "Spring Security"),
    ("spring/servlet", "Servlet / JSP"),
    ("os", "운영체제"), ("network", "네트워크"), ("web", "Web"), ("design", "설계"),
]
SKIP = {".git", ".github", "assets", "scripts"}
LINK = re.compile(r"\]\((<[^>]*>|(?:[^()\s]|\([^()\s]*\))+)\)")


def nfc(s):
    return unicodedata.normalize("NFC", str(s))


def url(path):
    s = nfc(path.relative_to(ROOT).as_posix())
    for a, b in (("%", "%25"), (" ", "%20"), ("(", "%28"), (")", "%29"), ("#", "%23"), ("?", "%3F")):
        s = s.replace(a, b)
    return "./" + s


def title(path):
    # 책 챕터(01-...)는 본문 제목을, 나머지는 파일명을 쓴다.
    if re.match(r"\d\d-", path.name):
        m = re.search(r"^# +(.+?)\s*$", path.read_text(encoding="utf-8"), re.M)
        if m:
            return m.group(1)
    return nfc(path.stem)


def build():
    old = README.read_text(encoding="utf-8") if README.exists() else ""
    order = {u: i for i, u in enumerate(LINK.findall(old))}

    def key(p):
        u = url(p / "README.md" if p.is_dir() else p)
        return (order.get(u, len(order)), nfc(p.name))

    sections = list(SECTIONS)
    known = [d for d, _ in sections]
    for p in sorted(ROOT.iterdir()):  # 새 최상위 폴더도 누락하지 않는다
        if p.is_dir() and p.name not in SKIP and not p.name.startswith("."):
            if not any(k == p.name or k.startswith(p.name + "/") for k in known):
                sections.append((p.name, p.name))
    out, count = ["# Today I Learned(TIL) Wiki", "",
                  "<!-- scripts/build_readme.py가 생성합니다. 직접 수정하지 마세요. -->", ""], 0
    for folder, name in sections:
        base = ROOT / folder
        if not base.is_dir():
            continue
        lines = []

        def walk(d, depth):
            nonlocal count
            pad = "  " * depth
            items = [p for p in d.iterdir() if p.name != "README.md" and
                     (p.suffix == ".md" or (p.is_dir() and any(p.rglob("*.md"))))]
            for p in sorted(items, key=key):
                if p.is_dir():
                    index = p / "README.md"
                    label = nfc(p.name)
                    lines.append(f"{pad}- [{label}]({url(index)})" if index.exists() else f"{pad}- {label}")
                    walk(p, depth + 1)
                else:
                    count += 1
                    lines.append(f"{pad}- [{title(p)}]({url(p)})")

        walk(base, 0)
        if lines:
            out += [f"## {name}", "", *lines, ""]
    README.write_text("\n".join(out), encoding="utf-8")
    print(f"README.md: 글 {count}개")


def check():
    files = {nfc(p.relative_to(ROOT).as_posix()) for p in ROOT.rglob("*")
             if p.is_file() and ".git" not in p.relative_to(ROOT).parts}
    bad = 0
    for p in sorted(ROOT.rglob("*.md")):
        text = re.sub(r"^ *```.*?^ *```", "", p.read_text(encoding="utf-8"), flags=re.M | re.S)
        for raw in LINK.findall(text):
            u = raw.strip("<>")
            if re.match(r"[a-z]+:", u) or u.startswith("#"):
                continue
            target = unquote(u.split("#")[0])
            full = ROOT / target.lstrip("/") if target.startswith("/") else p.parent / target
            try:
                rel = nfc(full.resolve().relative_to(ROOT).as_posix())
            except ValueError:
                rel = None
            if rel not in files:
                bad += 1
                print(f"깨진 링크: {nfc(p.relative_to(ROOT))} -> {u}")
    return bad


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(1 if check() else 0)
    build()
