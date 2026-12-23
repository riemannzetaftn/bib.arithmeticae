#!/usr/bin/env python3
"""Arithmetic-Atlas(Overleaf)의 .tex를 docs/ 아래 Markdown으로 바꾼다.

  python scripts/atlas2md.py ATLAS_DIR              # 변환해서 docs/에 쓰기
  python scripts/atlas2md.py ATLAS_DIR --check      # 쓰지 않고 경고만 확인
  python scripts/atlas2md.py ATLAS_DIR --include-unpublished   # 미게시 글까지 (로컬 확인용)

경로 규칙:  2_Mainmatters/<분야>/<과목>/Chapter-N/Section-M.tex → docs/<같은 경로>/Section-M.md
            (분야, 과목, Chapter의 소개글은 각 폴더의 index.tex → index.md)
게시 규칙:  '% publish: false' 줄이 있으면 미게시. index.tex에 쓰면 그 폴더 전체가 미게시.
번호 규칙:  미게시 글까지 포함해서 세므로 PDF의 번호와 같다.
안전 장치:  이 스크립트가 만든 파일만 고치거나 지운다. 직접 쓴 .md가 같은 자리에 있으면 건너뛴다.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
MAIN = "2_Mainmatters"
GENERATED = "generated_from"

# TeX 환경 → 표시 이름. thm 카운터(Chapter 단위)를 공유하는 환경
NUMBERED = {"definition": "Definition", "theorem": "Theorem", "lemma": "Lemma",
            "proposition": "Proposition", "corollary": "Corollary",
            "example": "Example", "remark": "Remark"}
# 번호 없는 환경 → (admonition 타입, 제목)
UNNUMBERED = {"notation": ("notation", "Notation"), "recall": ("recall", "Recall"),
              "note": ("note", "Note"), "theorem*": ("theorem-star", "Theorem"),
              "proof": ("proof", "Proof")}
BOXES = set(NUMBERED) | set(UNNUMBERED) | {"exercise", "solution"}
DIAGRAMS = r"tikzcd|tikzpicture|tabular"
EQUATIONS = r"equation|align|gather|multline"

warnings = []


def warn(src, msg):
    warnings.append((src, msg))


# ---------------------------------------------------------------- TeX 읽기 도우미

def strip_comments(t):
    out = []
    for line in t.split("\n"):
        m = re.search(r"(?<!\\)(?:\\\\)*%", line)
        if not m:
            out.append(line + "\n")
        elif line[: m.end() - 1].strip():
            out.append(line[: m.end() - 1])          # TeX처럼 줄바꿈도 먹는다
    return "".join(out)


def group(t, i, op="{", cl="}"):
    """t[i] == op 일 때 짝이 맞는 cl 다음 위치."""
    depth = 0
    j = i
    while j < len(t):
        c = t[j]
        if c == "\\":
            j += 2
            continue
        if op == "[" and c == "{":                    # [ ... {]} ... ]
            j = group(t, j)
            continue
        if c == op:
            depth += 1
        elif c == cl:
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    raise ValueError(f"짝이 맞지 않는 괄호: {t[i:i + 60]!r}")


def env_end(t, name, i):
    """\\begin{name} 다음 위치 i에서 짝이 되는 \\end{name}의 (시작, 끝)."""
    depth = 1
    for m in re.finditer(r"\\(begin|end)\{" + re.escape(name) + r"\}", t[i:]):
        depth += 1 if m[1] == "begin" else -1
        if depth == 0:
            return i + m.start(), i + m.end()
    raise ValueError(f"\\end{{{name}}}가 없습니다")


def slug(label):
    return re.sub(r"[^A-Za-z0-9]+", "-", label).strip("-")


def split_rows(t):
    """align 등의 본문을 최상위 \\\\에서 나눈다."""
    rows, depth, i, last = [], 0, 0, 0
    while i < len(t):
        if t.startswith("\\\\", i):
            if depth == 0:
                rows.append(t[last:i])
                i += 2
                m = re.match(r"\*?\s*(\[[^\]]*\])?", t[i:])
                i += m.end() if m[1] else 0
                last = i
                continue
            i += 2
            continue
        m = re.match(r"\\(begin|end)\{[^}]*\}", t[i:])
        if m:
            depth += 1 if m[1] == "begin" else -1
            i += m.end()
            continue
        if t[i] == "\\":
            i += 2
            continue
        depth += {"{": 1, "}": -1}.get(t[i], 0)
        i += 1
    if t[last:].strip():
        rows.append(t[last:])
    return rows


# ---------------------------------------------------------------- 파일 하나

class Page:
    def __init__(self, atlas, path):
        self.path = path
        self.src = path.relative_to(atlas).as_posix()
        rel = path.relative_to(atlas / MAIN).with_suffix(".md")
        self.out = rel                                       # docs/ 기준 경로
        self.raw = path.read_text(encoding="utf-8-sig")
        head = re.findall(r"^[ \t]*%[ \t]*(\w+)[ \t]*:[ \t]*(.+?)[ \t]*$", self.raw, re.M)
        self.meta = {k.lower(): v for k, v in reversed(head)}
        self.hidden = self.meta.get("publish", "true").lower() in ("false", "no", "off")
        m = re.search(r"(?:^|/)Chapter-(\d+)/(?:Section-(\d+)|index)\.md$", rel.as_posix())
        self.chapter = int(m[1]) if m else None
        self.section = int(m[2] or 0) if m else None
        self.subject = rel.parent.parent if m else rel.parent
        self.store = {}                                      # 토큰 → 내용
        self.labels = {}                                     # 라벨 → (종류, 번호, 앵커)
        self.start = 0

    def keep(self, kind, value):
        key = f"Z{kind}{len(self.store)}Z"
        self.store[key] = value
        return key

    # ---- 1단계: 번호와 라벨을 모으고, pandoc이 모르는 것은 토큰으로 바꾼다
    def scan(self, thm, eqn):
        self.start = thm
        self.thm, self.eqn = thm, eqn
        self.exer = 0
        t = strip_comments(self.raw)
        t = re.sub(r"\\loadsection\s*\{\d+\}", "", t)
        t = re.sub(r"\\(?:hs|noindent|allowbreak|clearpage|newpage|thispagestyle\{\w+\})(?![A-Za-z])", " ", t)
        for m in re.finditer(r"\\citeneed\b", t):
            warn(self.src, "\\citeneed(인용 필요 표시)가 남아 있습니다")
        t = self.diagrams(t)
        t = self.equations(t)
        self.tex = self.structure(t)
        return self.thm, self.eqn

    def diagrams(self, t):
        cmd = re.compile(r"\\begin\{(center|figure\*?)\}(?:\[[^\]]*\])?|\\\[|\\begin\{(" + DIAGRAMS + r")\}")
        out, i = [], 0
        while True:
            m = cmd.search(t, i)
            if not m:
                break
            if m[1]:
                a, b = env_end(t, m[1], m.end())
                body = t[m.end():a]
            elif m[2]:
                a, b = env_end(t, m[2], m.end())
                body = t[m.start():b]
            else:
                a = t.index("\\]", m.end())
                b = a + 2
                body = t[m.end():a]
            if not re.search(r"\\begin\{(" + DIAGRAMS + r")\}", body):
                out.append(t[i:m.end()])                     # 그림이 아닌 center, 수식
                i = m.end()
                continue
            lines = [l for l in body.expandtabs(4).split("\n") if l.strip()]
            first, rest = lines[0].strip(), lines[1:]
            pad = min((len(l) - len(l.lstrip()) for l in rest), default=0)
            body = "\n".join([first] + [l[pad:].rstrip() for l in rest])
            if not m[1] and not m[2]:
                body = "\\(\\displaystyle " + body + "\\)"
            out += [t[i:m.start()], "\\[" + self.keep("DIAG", body) + "\\]"]
            i = b
        return "".join(out) + t[i:]

    def number_eq(self, body):
        """식 하나(한 줄)의 라벨을 떼고 \\tag를 붙인다."""
        labels = re.findall(r"\\label\{([^}]*)\}", body)
        body = re.sub(r"\\label\{[^}]*\}", "", body)
        tag = re.search(r"\\tag\*?\{([^}]*)\}", body)
        if tag:
            num = tag[1]
        elif re.search(r"\\(?:notag|nonumber)(?![A-Za-z])", body):
            return body, []
        else:
            self.eqn += 1
            num = f"{self.chapter}.{self.eqn}" if self.chapter else str(self.eqn)
            body = body.rstrip() + f" \\tag{{{num}}}"
        for l in labels:
            self.labels[l] = ("Equation", num, slug(l))
        return body, [slug(l) for l in labels]

    def equations(self, t):
        pat = re.compile(r"\\begin\{(" + EQUATIONS + r")(\*?)\}")
        out, i = [], 0
        while (m := pat.search(t, i)):
            a, b = env_end(t, m[1] + m[2], m.end())
            body, name, ids = t[m.end():a], m[1], []
            if not m[2]:
                rows = [body] if name in ("equation", "multline") else split_rows(body)
                done = [self.number_eq(r) for r in rows]
                body = " \\\\ ".join(r.strip() for r, _ in done)
                ids = [x for _, l in done for x in l]
            if name == "equation":
                tex = body
            elif m[2]:
                inner = {"align": "aligned", "gather": "gathered", "multline": "gathered"}[name]
                tex = f"\\begin{{{inner}}}{body}\\end{{{inner}}}"
            else:
                tex = f"\\begin{{{name}}}{body}\\end{{{name}}}"
            out += [t[i:m.start()], "\\[" + self.keep("EQ", (tex, ids)) + "\\]"]
            i = b
        return "".join(out) + t[i:]

    def structure(self, t):
        pat = re.compile(
            r"\\begin\{(?P<b>[A-Za-z]+\*?)\}|\\end\{(?P<e>[A-Za-z]+\*?)\}"
            r"|\\(?P<h>chapter|section|subsection|subsubsection)(?P<star>\*?)\s*(?=[\[{])"
            r"|\\label\{(?P<l>[^}]*)\}|\\(?P<item>item)(?![A-Za-z])"
            r"|\\setcounter\{enumi+\}\{(?P<set>\d+)\}"
            r"|\\(?P<ref>[cC]ref|ref|eqref|autoref|hyperref|extref)(?P<rs>\*?)\s*(?=[\[{])")
        out, i, stack = [], 0, []
        last_head = None
        sub = [0, 0]
        while (m := pat.search(t, i)):
            out.append(t[i:m.start()])
            i = m.end()
            if m["b"]:
                name = m["b"]
                if name not in BOXES:
                    stack.append([name, None, 0])
                    out.append(m[0])
                    continue
                title = ""
                o = re.match(r"\s*\[", t[i:])
                if o:
                    e = group(t, i + o.end() - 1, "[", "]")
                    title = t[i + o.end():e - 1]
                    i = e
                target = None
                if name in NUMBERED:
                    self.thm += 1
                    num = f"{self.chapter}.{self.thm}" if self.chapter else str(self.thm)
                    target = [NUMBERED[name], num, None]
                elif name == "exercise":
                    self.exer += 1
                    target = ["Exercise", f"{self.chapter}.{self.section}.{self.exer}", None]
                box = {"env": name, "target": target}
                stack.append([name, target, 0])
                key = self.keep("BEG", box)
                stack[-1].append(key)
                # 제목 안의 참조, 라벨도 처리되도록 토큰 뒤에 그대로 둔다
                out.append(f"\n\n{key} {title}\n\n")
            elif m["e"]:
                if not stack or stack[-1][0] != m["e"]:
                    raise ValueError(f"\\end{{{m['e']}}}의 짝이 맞지 않습니다")
                top = stack.pop()
                out.append(f"\n\n{top[3].replace('ZBEG', 'ZEND')}\n\n" if len(top) > 3 else m[0])
            elif m["h"]:
                if t[i] == "[":
                    i = group(t, i, "[", "]")
                e = group(t, i)
                h = m["h"]
                num, kind = None, "Section"
                if not m["star"] and self.chapter:
                    if h == "chapter":
                        num, kind = str(self.chapter), "Chapter"
                    elif h == "section":
                        num = f"{self.chapter}.{self.section}"
                    elif h == "subsection":
                        sub = [sub[0] + 1, 0]
                        num = f"{self.chapter}.{self.section}.{sub[0]}"
                last_head = [kind, num, "" if h in ("chapter", "section") else None]
                out.append(f"\\{h}{t[i:e]}")
                i = e
                n = re.match(r"\s*\\label\{([^}]*)\}", t[i:])
                if n:
                    i += n.end()
                    if last_head[2] is None:
                        last_head[2] = slug(n[1])
                        out[-1] = f"\\{h}{{{self.keep('HID', last_head[2])} {out[-1][len(h) + 2:-1]}}}"
                    self.labels[n[1]] = tuple(last_head)
            elif m["l"] is not None:
                l = m["l"]
                boxed = next((s for s in reversed(stack) if s[1] or s[0] == "enumerate"), None)
                if boxed and boxed[1]:                       # 정리 환경의 라벨
                    boxed[1][2] = boxed[1][2] or slug(l)
                    self.labels[l] = tuple(boxed[1])
                    continue
                if boxed:
                    self.labels[l] = ("Item", f"({boxed[2]})", slug(l))
                else:                                        # 문단에 붙인 라벨: \hyperref로만 참조
                    self.labels[l] = ("", None, slug(l))
                out.append(self.keep("ANC", slug(l)))
            elif m["item"]:
                if stack:
                    stack[-1][2] += 1
                out.append(m[0])
            elif m["set"]:
                if stack:
                    stack[-1][2] = int(m["set"])
                out.append(m[0])
            else:
                r = m["ref"]
                if r == "hyperref" and t[i] == "[":
                    e = group(t, i, "[", "]")
                    out.append(f"\\href{{{self.keep('LNK', t[i + 1:e - 1])}}}")
                elif r == "extref":
                    e = group(t, i)
                    out.append(f"\\href{{{self.keep('LNK', t[i + 1:e - 1])}}}")
                else:
                    e = group(t, i)
                    out.append(self.keep("REF", (r, [x.strip() for x in t[i + 1:e - 1].split(",")])))
                i = e
        if stack:
            raise ValueError(f"\\begin{{{stack[-1][0]}}}가 닫히지 않았습니다")
        out.append(t[i:])
        return "".join(out)


# ---------------------------------------------------------------- pandoc AST → Markdown

PANDOC_DEFS = r"""
\newcommand{\term}[1]{\emph{#1}}
\newcommand{\citeneed}[1]{#1}
"""
SPECIAL = re.compile(r"([\\`*_\[\]<>])")
TOKEN = re.compile(r"Z(REF|ANC|HID)\d+Z")


class Writer:
    def __init__(self, page, book):
        self.p, self.book = page, book

    def w(self, msg):
        warn(self.p.src, msg)

    def link(self, label, everywhere=False):
        """(대상 Page, (종류, 번호, 앵커)) 또는 None."""
        if (hit := self.book.find(self.p, label, everywhere)) is None:
            self.w(f"찾을 수 없는 라벨: {label}")
        return hit

    def url(self, page, anchor):
        if page is self.p:
            return f"#{anchor}" if anchor else self.p.out.name
        rel = os.path.relpath(page.out, self.p.out.parent).replace(os.sep, "/")
        return rel + (f"#{anchor}" if anchor else "")

    def ref(self, key, plain=False):
        cmd, labels = self.p.store[key]
        out = []
        for l in labels:
            hit = self.link(l)
            if not hit:
                out.append(f"**?{slug(l)}**" if not plain else "?")
                continue
            page, (kind, num, anchor) = hit
            if num is None:
                self.w(f"번호가 없는 라벨은 \\hyperref[{l}]{{글자}}로 참조하세요")
                num = "?"
            if cmd == "eqref" or (kind == "Equation" and cmd != "ref"):
                text = f"({num})" if cmd == "eqref" else f"Equation ({num})"
            elif cmd == "ref":
                text = num
            else:
                text = f"{kind} {num}"
            out.append(text if plain or not self.book.visible(page) else f"[{text}]({self.url(page, anchor)})")
        return out[0] if len(out) == 1 else ", ".join(out[:-1]) + " and " + out[-1]

    # ---- 수식
    def math(self, s):
        s = re.sub(r"ZREF\d+Z", lambda m: self.ref(m[0], plain=True), s)
        s = re.sub(r"ZANC\d+Z", "", s)
        return re.sub(r"\s+", " ", s).strip()

    def display(self, s):
        """디스플레이 수식 또는 다이어그램 → 블록(줄 목록)."""
        s = s.strip()
        if re.fullmatch(r"ZDIAG\d+Z", s):
            body = re.sub(r"ZREF\d+Z", lambda m: self.ref(m[0], plain=True), self.p.store[s])
            return ["```tikzcd", *body.split("\n"), "```"]
        if re.fullmatch(r"ZEQ\d+Z", s):
            tex, ids = self.p.store[s]
            pre = [f'<span id="{i}"></span>' for i in ids]
            return ["".join(pre), "", f"\\[{self.math(tex)}\\]"] if pre else [f"\\[{self.math(tex)}\\]"]
        return [f"\\[{self.math(s)}\\]"]

    # ---- 인라인: [문자열 또는 블록(list)]을 돌려준다
    def text(self, s):
        s = SPECIAL.sub(r"\\\1", s)

        def tok(m):
            if m[1] == "REF":
                return self.ref(m[0])
            if m[1] == "ANC":
                return f'<span id="{self.p.store[m[0]]}"></span>'
            return ""
        s = TOKEN.sub(tok, s)
        if left := re.search(r"Z(BEG|END|LNK|EQ|DIAG)\d+Z", s):
            raise ValueError(f"처리하지 못한 토큰 {left[0]}")
        return s

    def inl(self, xs):
        parts = [""]

        def add(s):
            if isinstance(parts[-1], str):
                parts[-1] += s
            else:
                parts.append(s)

        def wrap(ys, a, b):
            for q in self.inl(ys):
                if isinstance(q, str):
                    core = q.strip()
                    if core:
                        pre = q[: len(q) - len(q.lstrip())]
                        add(pre + a + core + b + q[len(q.rstrip()):])
                    else:
                        add(q)
                else:
                    parts.append(q)

        for x in xs:
            k, c = x["t"], x.get("c")
            if k == "Str":
                add(self.text(c))
            elif k in ("Space", "SoftBreak"):
                add(" ")
            elif k == "LineBreak":
                add("<br>")
            elif k == "Emph":
                wrap(c, "*", "*")
            elif k == "Strong":
                wrap(c, "**", "**")
            elif k in ("Underline", "SmallCaps", "Strikeout"):
                wrap(c, "", "")
            elif k in ("Superscript", "Subscript"):
                t = "sup" if k == "Superscript" else "sub"
                wrap(c, f"<{t}>", f"</{t}>")
            elif k == "Quoted":
                a, b = ("‘", "’") if c[0]["t"] == "SingleQuote" else ("“", "”")
                add(a)
                wrap(c[1], "", "")
                add(b)
            elif k == "Code":
                add(f"`{c[1]}`")
            elif k == "Math":
                if c[0]["t"] == "InlineMath":
                    add(f"\\({self.math(c[1])}\\)")
                else:
                    parts.append(self.display(c[1]))
            elif k == "Span":
                wrap(c[1], "", "")
            elif k == "Cite":
                items = []
                for z in c[0]:
                    loc = "".join(q for q in self.inl(z["citationSuffix"]) if isinstance(q, str)).strip(" ,\xa0")
                    items.append("@" + z["citationId"] + (f", {loc}" if loc else ""))
                add("[" + "; ".join(items) + "]")
            elif k == "Link":
                url = c[2][0]
                if url.startswith("ZLNK"):
                    hit = self.link(self.p.store[url], everywhere=True)
                    if hit and self.book.visible(hit[0]):
                        wrap(c[1], "[", f"]({self.url(hit[0], hit[1][2])})")
                    else:
                        wrap(c[1], "", "")
                else:
                    wrap(c[1], "[", f"](<{url}>)")
            elif k == "Note":
                self.notes.append(self.blocks(c))
                add(f"[^{len(self.notes)}]")
            elif k == "Image":
                self.w(f"그림 파일은 아직 지원하지 않습니다: {c[2][0]}")
            elif k == "RawInline":
                self.w(f"블로그로 옮기지 못한 명령: {c[1][:60]}")
            else:
                self.w(f"지원하지 않는 인라인: {k}")
        return parts

    def one_line(self, xs):
        return " ".join(q.strip() for q in self.inl(xs) if isinstance(q, str)).strip()

    def para(self, xs):
        """문단 하나 → 블록들. 중간의 디스플레이 수식에서 문단을 나눈다."""
        out = []
        for q in self.inl(xs):
            if isinstance(q, str):
                q = re.sub(r" +", " ", q).strip()
                q = re.sub(r"^(\d+)([.)]) ", r"\1\\\2 ", q)      # 우연히 목록이 되는 것 방지
                q = re.sub(r"^([-+#]|!!!|\?\?\?)", r"\\\1", q)
                if q:
                    out.append([q])
            else:
                out.append(q)
        return out

    # ---- 블록: 블록은 줄 목록
    def join(self, blocks):
        out = []
        for b in blocks:
            if out:
                out.append("")
            out += b
        return out

    def indent(self, lines):
        return ["    " + l if l else "" for l in lines]

    @staticmethod
    def marker(b, kind):
        if b["t"] in ("Para", "Plain") and b["c"] and b["c"][0]["t"] == "Str":
            m = re.fullmatch(rf"(Z{kind}\d+Z)", b["c"][0]["c"])
            return m and m[1]
        return None

    def blocks(self, bs, depth=0):
        return self.join(self.block_list(bs, depth))

    def block_list(self, bs, depth=0):
        out, i = [], 0
        while i < len(bs):
            b = bs[i]
            k, c = b["t"], b.get("c")
            i += 1
            if key := self.marker(b, "BEG"):
                end = key.replace("ZBEG", "ZEND")
                j = i
                while self.marker(bs[j], "END") != end:
                    j += 1
                out.append(self.box(self.p.store[key], b["c"][1:], bs[i:j]))
                i = j + 1
            elif k in ("Para", "Plain"):
                out += self.para(c)
            elif k == "Header":
                out.append([self.header(c)])
            elif k in ("BulletList", "OrderedList"):
                out.append(self.list(k, c, depth))
            elif k == "Div":
                out += self.block_list(c[1], depth)
            elif k == "BlockQuote":
                out.append(["> " + l if l else ">" for l in self.blocks(c)])
            elif k == "CodeBlock":
                out.append(["```", *c[1].split("\n"), "```"])
            elif k == "HorizontalRule":
                out.append(["---"])
            elif k == "RawBlock":
                self.w(f"블로그로 옮기지 못한 환경/명령: {c[1][:60]!r}")
            else:
                self.w(f"지원하지 않는 블록: {k}")
        return out

    def header(self, c):
        level, _, xs = c
        hid = xs and xs[0]["t"] == "Str" and re.fullmatch(r"ZHID\d+Z", xs[0]["c"])
        text = self.one_line(xs[1:] if hid else xs)
        p = self.p
        level -= self.top                                    # chapter/section → #
        if level == 1 and p.chapter:
            text = f"Section {p.section}. {text}" if p.section else f"Chapter {p.chapter}. {text}"
        return "#" * max(level, 1) + " " + text + (f" {{ #{p.store[hid[0]]} }}" if hid else "")

    def list(self, kind, c, depth):
        items = c if kind == "BulletList" else c[1]
        start = 1 if kind == "BulletList" else c[0][0]
        style = "" if kind == "BulletList" else c[0][1]["t"]
        types = {"LowerAlpha": "a", "UpperAlpha": "A", "LowerRoman": "i", "UpperRoman": "I"}
        nested = depth + (kind == "OrderedList")
        typ = types.get(style) or ({2: "a", 3: "i"}.get(nested) if style == "DefaultStyle" else None)
        out = []
        for n, item in enumerate(items):
            bl = self.block_list(item, nested) or [[""]]
            if n == 0 and kind == "OrderedList" and (start != 1 or typ):
                # number_theorems.py가 <ol start type>으로 옮긴다
                attrs = (f' data-start="{start}"' if start != 1 else "") + (f' data-type="{typ}"' if typ else "")
                mark = f"<span{attrs}></span>"
                if bl[0][0].startswith(("```", "\\[", "!!!", "???")):
                    bl.insert(0, [mark])
                else:
                    bl[0][0] = mark + bl[0][0]
            lines = self.join(bl)
            mark = "-   " if kind == "BulletList" else f"{start + n}.".ljust(4)
            body = self.indent(lines)
            body[0] = mark + lines[0]
            if out and out[-1] and len(bl) > 1:
                out.append("")
            out += body
            if len(bl) > 1:
                out.append("")
        while out and out[-1] == "":
            out.pop()
        return out

    def box(self, box, title, body):
        env, target = box["env"], box["target"]
        title = self.one_line(title).replace('"', "”")
        if env == "solution":
            head = f'??? solution "{title or "Solution"}"'
        elif env in UNNUMBERED:
            typ, name = UNNUMBERED[env]
            if env == "proof":
                name = title or name
            elif title:
                name = f"{name} ({title})"
            head = f'!!! {typ} "{name}"'
        else:
            head = f"!!! {env}" + (f' "{title}"' if title else "")
        lines = self.blocks(body)
        if target and target[2]:                             # 라벨: number_theorems.py가 박스로 옮긴다
            lines = [f'<span id="{target[2]}" data-box-id></span>', ""] + lines
        return [head, "", *self.indent(lines)]

    # ---- 페이지
    def render(self, pandoc):
        p = self.p
        self.notes = []
        self.top = 0
        r = subprocess.run([pandoc, "-f", "latex+raw_tex", "-t", "json", "--top-level-division=section"],
                           input=PANDOC_DEFS + p.tex, capture_output=True, encoding="utf-8")
        if r.returncode:
            raise ValueError(r.stderr.strip())
        doc = json.loads(r.stdout)["blocks"]
        # pandoc은 \chapter가 있으면 section을 한 단계 내린다. 파일의 첫 제목이 '#'가 되게 맞춘다
        levels = [b["c"][0] for b in doc if b["t"] == "Header"]
        self.top = (min(levels) - 1) if levels else 0
        lines = self.blocks(doc)
        for n, note in enumerate(self.notes, 1):
            lines += ["", f"[^{n}]: " + note[0], *self.indent(note[1:])]
        fm = ["---"]
        for k in ("title", "weight"):
            if k in p.meta:
                fm.append(f"{k}: {p.meta[k]}")
        fm += [f"{GENERATED}: {p.src}   # 자동 생성: 직접 고치지 마세요", "---", ""]
        if p.chapter:                                        # 앞쪽 미게시 글까지 센 시작 번호
            at = next((i for i, l in enumerate(lines) if l.startswith("# ")), -1)
            lines[at + 1:at + 1] = ["", f'<span data-thm-start="{p.start}"></span>']
        return "\n".join(fm + lines).rstrip() + "\n"


# ---------------------------------------------------------------- 전체

class Book:
    def __init__(self, atlas, include_unpublished):
        self.all = include_unpublished
        base = atlas / MAIN
        files = [f for f in base.rglob("*.tex")
                 if f.stem == "index" or re.fullmatch(r"Section-\d+", f.stem)]
        self.pages = sorted((Page(atlas, f) for f in files),
                            key=lambda p: (p.subject.as_posix(), p.chapter or 0, p.section or 0))
        self.hidden_dirs = {p.out.parent for p in self.pages if p.hidden and p.out.stem == "index"}
        thm, eqn, now = 0, 0, None
        self.failed = set()
        for p in self.pages:
            if (p.subject, p.chapter) != now:
                thm, eqn, now = 0, 0, (p.subject, p.chapter)
            try:
                thm, eqn = p.scan(thm, eqn)
            except ValueError as e:
                self.fail(p, e)
        self.where = {}
        for p in self.pages:
            for l in p.labels:
                self.where.setdefault(l, []).append(p)
        for l, ps in self.where.items():
            subj = [p.subject for p in ps]
            if len(set(subj)) < len(subj):
                warn(ps[-1].src, f"같은 과목에 중복된 라벨: {l}")

    def fail(self, p, e):
        self.failed.add(p)
        warn(p.src, f"오류: {e}")

    def visible(self, p):
        if p in self.failed:
            return False
        if self.all:
            return True
        return not p.hidden and not any(d == p.out.parent or d in p.out.parents for d in self.hidden_dirs)

    def find(self, page, label, everywhere):
        ps = self.where.get(label, [])
        same = [p for p in ps if p.subject == page.subject]
        if same:
            return same[0], same[0].labels[label]
        if ps and not everywhere:
            warn(page.src, f"다른 과목의 라벨은 PDF에서 ??가 됩니다. \\extref{{{label}}}{{글자}}를 쓰세요")
        if len(ps) > 1:
            warn(page.src, f"라벨 {label}이 여러 과목에 있습니다: {', '.join(p.src for p in ps)}")
        return (ps[0], ps[0].labels[label]) if ps else None


def generated(md):
    return re.match(r"---\n(?:.*\n)*?" + GENERATED + r":", md.read_text(encoding="utf-8")) is not None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("atlas", type=Path)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--include-unpublished", action="store_true")
    a = ap.parse_args()
    import pypandoc
    pandoc = pypandoc.get_pandoc_path()

    atlas = a.atlas.resolve()
    if not (atlas / MAIN).is_dir():
        sys.exit(f"{atlas / MAIN} 폴더가 없습니다")
    book = Book(atlas, a.include_unpublished)
    result = {}
    # 옮길 수 없는 글을 먼저 가려내서, 그 글로 가는 링크가 생기지 않게 한다
    for p in book.pages:
        md = DOCS / p.out
        if md.exists() and not generated(md) and book.visible(p):
            warn(p.src, f"직접 쓴 docs/{p.out}가 있어서 건너뜁니다. TeX로 옮기려면 그 .md를 지우세요")
            p.skip = True
        else:
            p.skip = False
    for p in book.pages:
        if p.skip or not book.visible(p):
            continue
        try:
            result[DOCS / p.out] = Writer(p, book).render(pandoc)
        except (ValueError, IndexError) as e:
            book.fail(p, e)

    failed_out = {DOCS / p.out for p in book.failed}
    if not a.check:
        for md in DOCS.rglob("*.md"):                        # 미게시로 바뀌었거나 지워진 글
            if md not in result and md not in failed_out and generated(md):
                md.unlink()
                print(f"삭제: {md.relative_to(ROOT)}")
        for md, text in result.items():
            if not md.exists() or md.read_text(encoding="utf-8") != text:
                md.parent.mkdir(parents=True, exist_ok=True)
                md.write_text(text, encoding="utf-8")
                print(f"작성: {md.relative_to(ROOT)}")
        for md in result:                                    # 분야 폴더에 index.md가 없으면 메뉴에 안 나온다
            for d in list(md.relative_to(DOCS).parents)[:-1]:
                if not (DOCS / d / "index.md").exists():
                    warn("docs/" + d.as_posix(), "index.md가 없습니다 (소개글 index.tex를 만드세요)")

    for src, msg in dict.fromkeys(warnings):
        print(f"::warning title=atlas2md::{src}: {msg}")
    n = sum(not book.visible(p) and p not in book.failed for p in book.pages)
    print(f"게시 {len(result)}쪽, 미게시 {n}쪽, 오류 {len(book.failed)}쪽, 경고 {len(set(warnings))}건")
    sys.exit(1 if book.failed else 0)


if __name__ == "__main__":
    main()
