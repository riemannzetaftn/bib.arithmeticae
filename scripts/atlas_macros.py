#!/usr/bin/env python3
"""Overleaf의 매크로와 참고문헌을 블로그에 맞춰 준다.

  python scripts/atlas_macros.py ATLAS_DIR

  0_Preamble/Macros.tex                  → docs/javascripts/macros.js   (본문 수식, MathJax)
  0_Preamble/Diagrams.tex + Macros.tex   → scripts/tikzcd_preamble.tex  (다이어그램, LaTeX)
  refs.bib                               → references.bib

Macros.tex에는 한 줄에 정의 하나씩 쓴다. MathJax가 못 쓰는 줄 끝에는 '% tex-only'를 붙인다.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from atlas2md import ROOT, group, strip_comments

HEAD = re.compile(r"\\(newcommand|renewcommand|providecommand|DeclareMathOperator|def)(\*?)\s*\{?(\\(?:[A-Za-z]+|.))\}?\s*(?:\[(\d)\])?\s*(?=\{)")


def mathjax_macros(tex):
    out, bad = {}, []
    for line in tex.splitlines():
        if re.search(r"%\s*tex-only\s*$", line):
            continue
        code = strip_comments(line).strip()
        if not code:
            continue
        code = re.sub(r"^\\providecommand\{\\\w+\}\{\}", "", code)
        m = HEAD.match(code)
        if not m:
            bad.append(line)
            continue
        end = group(code, m.end())
        body = code[m.end() + 1:end - 1]
        if code[end:].strip():
            bad.append(line)
            continue
        if m[1] == "DeclareMathOperator":
            body = f"\\operatorname{m[2]}{{{body}}}"
        out[m[3][1:]] = [body, int(m[4])] if m[4] else body
    return out, bad


def bib_keys(text):
    return set(re.findall(r"^\s*@(?!comment|string|preamble)\w+\s*\{\s*([^,\s]+)", text, re.M | re.I))


def write(path, text):
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")
        print(f"갱신: {path.relative_to(ROOT)}")


def main():
    atlas = Path(sys.argv[1])
    macros = (atlas / "0_Preamble/Macros.tex").read_text(encoding="utf-8")
    diagrams = (atlas / "0_Preamble/Diagrams.tex").read_text(encoding="utf-8")

    js, bad = mathjax_macros(macros)
    for line in bad:
        print(f"::warning title=atlas_macros::읽지 못한 정의 (한 줄에 하나씩, 또는 % tex-only): {line.strip()}")
    write(ROOT / "docs/javascripts/macros.js",
          "// 자동 생성: Arithmetic-Atlas의 0_Preamble/Macros.tex를 고치세요\n"
          "window.ATLAS_MACROS = " + json.dumps(js, indent=2, ensure_ascii=False) + ";\n")

    template = (ROOT / "scripts/tikzcd_template.tex").read_text(encoding="utf-8")
    write(ROOT / "scripts/tikzcd_preamble.tex",
          template.replace("%%DIAGRAMS%%", diagrams.strip()).replace("%%MACROS%%", macros.strip()))

    bib, old = (atlas / "refs.bib").read_text(encoding="utf-8"), ROOT / "references.bib"
    lost = bib_keys(old.read_text(encoding="utf-8")) - bib_keys(bib) if old.exists() else set()
    if lost:
        print(f"::warning title=atlas_macros::refs.bib에 없는 항목이 있어 references.bib를 바꾸지 않았습니다: {', '.join(sorted(lost))}")
    else:
        write(old, bib)


if __name__ == "__main__":
    main()
