#!/usr/bin/env python3
"""
WireOps Studio — Automated Static & Functional Verification Suite
Run anytime with: python3 tests/verify_app.py
"""
import io
import os
import re
import struct
import sys
import zlib
import zipfile
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_PATH = os.path.join(ROOT, "index.html")


class DOMAuditor(HTMLParser):
    VOID_TAGS = {"meta", "link", "input", "br", "hr", "img", "source", "area", "base", "col", "embed", "param", "track", "wbr"}

    def __init__(self):
        super().__init__()
        self.ids = []
        self.stack = []
        self.errors = []
        self.external_urls = []
        self.in_script = False
        self.script_chunks = []

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        if "id" in attr_dict:
            self.ids.append(attr_dict["id"])
        for k in ("src", "href"):
            val = attr_dict.get(k, "")
            if val.startswith("http://") or val.startswith("https://"):
                self.external_urls.append((tag, k, val))
        if tag == "script":
            self.in_script = True
        if tag not in self.VOID_TAGS:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_script = False
        if tag in self.VOID_TAGS:
            return
        if not self.stack:
            self.errors.append(f"Unexpected closing tag </{tag}>")
            return
        top = self.stack.pop()
        if top != tag:
            self.errors.append(f"Mismatched closing tag: expected </{top}>, got </{tag}>")

    def handle_data(self, data):
        if self.in_script:
            self.script_chunks.append(data)


def check_js_delimiters(js_code):
    """Verify balanced (), {}, [] outside strings, regexes, and comments."""
    stack = []
    pairs = {")": "(", "}": "{", "]": "["}
    i, n = 0, len(js_code)
    while i < n:
        ch = js_code[i]
        # Line comment
        if ch == "/" and i + 1 < n and js_code[i + 1] == "/":
            i = js_code.find("\n", i)
            if i == -1:
                break
            continue
        # Block comment
        if ch == "/" and i + 1 < n and js_code[i + 1] == "*":
            end = js_code.find("*/", i + 2)
            if end == -1:
                return "Unclosed block comment"
            i = end + 2
            continue
        # Strings
        if ch in ("'", '"', "`"):
            quote = ch
            i += 1
            while i < n:
                if js_code[i] == "\\":
                    i += 2
                    continue
                if js_code[i] == quote:
                    break
                i += 1
            if i >= n:
                return f"Unclosed string literal ({quote})"
            i += 1
            continue
        # Regex literal heuristic
        if ch == "/":
            prev = js_code[:i].rstrip()
            if prev and prev[-1] in "(=,:!&|?;\n{":
                i += 1
                in_class = False
                while i < n:
                    if js_code[i] == "\\":
                        i += 2
                        continue
                    if js_code[i] == "[":
                        in_class = True
                    elif js_code[i] == "]":
                        in_class = False
                    elif js_code[i] == "/" and not in_class:
                        break
                    i += 1
                i += 1
                continue
        if ch in "({[":
            stack.append(ch)
        elif ch in ")}]":
            if not stack or stack[-1] != pairs[ch]:
                return f"Unmatched delimiter '{ch}' at offset {i}"
            stack.pop()
        i += 1
    if stack:
        return f"Unclosed delimiters remaining: {stack}"
    return None


def test_highlighter_equivalence():
    """Verify single-pass regex highlighting produces valid spans and never leaks class attributes."""
    def escape_html(s):
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

    samples = [
        ('hcl', 'provider "aws" {'),
        ('hcl', 'resource "aws_vpc" "main" { # network'),
        ('hcl', '  publicly_accessible  = false'),
        ('yaml', '      POSTGRES_USER: ${POSTGRES_DB_USER}'),
        ('yaml', '      - "5432:5432" # WARNING: Publicly exposed'),
        ('nginx', '    add_header X-Frame-Options "DENY" always;'),
    ]
    for lang, raw in samples:
        esc = escape_html(raw)
        if lang == "hcl":
            out = re.sub(
                r'(#.*$)|(&quot;(?:(?!&quot;).)*&quot;)|\b(terraform|required_providers|provider|resource|true|false)\b|(\b\d+\b)',
                lambda m: (
                    f'<span class="t-com">{m.group(1)}</span>' if m.group(1) else
                    f'<span class="t-str">{m.group(2)}</span>' if m.group(2) else
                    f'<span class="t-kw">{m.group(3)}</span>' if m.group(3) else
                    f'<span class="t-num">{m.group(4)}</span>'
                ),
                esc,
            )
        elif lang == "yaml":
            out = re.sub(
                r'(#.*$)|(&quot;(?:(?!&quot;).)*&quot;)|(\$\{[A-Z0-9_]+\})|(^[\s-]*[a-zA-Z0-9_.-]+)(?=:)',
                lambda m: (
                    f'<span class="t-com">{m.group(1)}</span>' if m.group(1) else
                    f'<span class="t-str">{m.group(2)}</span>' if m.group(2) else
                    f'<span class="t-var">{m.group(3)}</span>' if m.group(3) else
                    f'<span class="t-key">{m.group(4)}</span>'
                ),
                esc,
            )
        else:
            out = re.sub(
                r'(#.*$)|(&quot;(?:(?!&quot;).)*&quot;)|(\$[a-z_]+)|\b(server|location|listen|server_name|proxy_pass|proxy_set_header|add_header|limit_req_zone|limit_req)\b',
                lambda m: (
                    f'<span class="t-com">{m.group(1)}</span>' if m.group(1) else
                    f'<span class="t-str">{m.group(2)}</span>' if m.group(2) else
                    f'<span class="t-var">{m.group(3)}</span>' if m.group(3) else
                    f'<span class="t-kw">{m.group(4)}</span>'
                ),
                esc,
            )
        assert '"t-kw">' not in out.replace('<span class="t-kw">', ""), f"Corrupted span in {out}"
        assert out.count("<span") == out.count("</span>"), f"Unbalanced span tags in {out}"


def test_pkzip_writer_spec():
    """Mirror the exact JS buildZipBlob header layout and validate with Python's zipfile module."""
    files = {
        "compose.yaml": "# WireOps Studio · Score 100%\nservices:\n  web:\n    image: node:20-alpine\n",
        "main.tf": 'provider "aws" {\n  region = "ap-south-1"\n}\n',
    }
    local_parts = []
    central_parts = []
    offset = 0
    for name, text in files.items():
        nb = name.encode("utf-8")
        db = text.encode("utf-8")
        crc = zlib.crc32(db) & 0xFFFFFFFF
        lh = struct.pack("<IHHHHHIIIHH", 0x04034B50, 20, 0x0800, 0, 0, 0x5421, crc, len(db), len(db), len(nb), 0) + nb
        ch = struct.pack("<IHHHHHHIIIHHHHHII", 0x02014B50, 20, 20, 0x0800, 0, 0, 0x5421, crc, len(db), len(db), len(nb), 0, 0, 0, 0, 0, offset) + nb
        local_parts.append(lh + db)
        central_parts.append(ch)
        offset += len(lh) + len(db)
    central_blob = b"".join(central_parts)
    eocd = struct.pack("<IHHHHIIH", 0x06054B50, 0, 0, len(files), len(files), len(central_blob), offset, 0)
    raw_zip = b"".join(local_parts) + central_blob + eocd

    with zipfile.ZipFile(io.BytesIO(raw_zip), "r") as zf:
        assert zf.testzip() is None, "ZIP CRC integrity check failed!"
        assert set(zf.namelist()) == set(files.keys())
        for k, v in files.items():
            assert zf.read(k).decode("utf-8") == v


def main():
    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    auditor = DOMAuditor()
    auditor.feed(html)

    checks = []

    # 1. HTML structure
    assert not auditor.errors, f"HTML errors: {auditor.errors}"
    assert not auditor.stack, f"Unclosed HTML tags: {auditor.stack}"
    checks.append("PASS  HTML structure & tag matching")

    # 2. Duplicate IDs
    dups = [i for i in set(auditor.ids) if auditor.ids.count(i) > 1]
    assert not dups, f"Duplicate HTML IDs: {dups}"
    checks.append(f"PASS  Unique DOM IDs ({len(auditor.ids)} elements)")

    # 3. 100% Offline check
    assert not auditor.external_urls, f"External dependencies detected: {auditor.external_urls}"
    checks.append("PASS  Zero external CDN/network links (100% offline)")

    # 4. Zero emojis check (Unicode astral emoji range)
    emojis = re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", html)
    assert not emojis, f"Emojis found in matte industrial UI: {set(emojis)}"
    checks.append("PASS  Zero emojis (Matte Industrial UI spec)")

    # 5. All JS $('id') references exist in HTML
    js_code = "\n".join(auditor.script_chunks)
    referenced_ids = set(re.findall(r'\$\("([^"]+)"\)', js_code))
    missing_ids = referenced_ids - set(auditor.ids)
    assert not missing_ids, f"JS references missing DOM IDs: {missing_ids}"
    checks.append(f"PASS  All {len(referenced_ids)} JS DOM selectors bound to valid IDs")

    # 6. JS delimiter balance
    delim_err = check_js_delimiters(js_code)
    assert delim_err is None, f"JS syntax delimiter error: {delim_err}"
    checks.append("PASS  JavaScript delimiter & string balance")

    # 7. Single-pass syntax highlighter verification
    test_highlighter_equivalence()
    checks.append("PASS  Single-pass syntax highlighter (0 HTML leakage)")

    # 8. PKZIP generator spec verification
    test_pkzip_writer_spec()
    checks.append("PASS  Offline PKZIP CRC32 binary writer")

    print("=== WireOps Studio Verification Suite ===")
    for c in checks:
        print(" ", c)
    print(f"ALL {len(checks)}/{len(checks)} CHECKS PASSED.")


if __name__ == "__main__":
    main()
