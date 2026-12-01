"""No Lua table constructor of either mod may set one key twice: the later value replaces the earlier in silence
(3.25.0's second "12Gauge" family entry took the birdshot out of every shotgun; found 2026-12-01).

    py tests/duplicate_keys_test.py
"""
import collections
import glob
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
KEY = re.compile(r'\s*(\[\s*"[^"]+"\s*\]|\[[\w.]+ \.\. "[^"]+"\]|\w+)\s*=')


def duplicates(path):
    """(line of the table's opener, key, count) for every key written twice in one table (by indentation: the mods'
    tables are written one key per line, four spaces in)."""
    found, stack = [], []
    for n, line in enumerate(open(path, encoding="utf-8").read().replace("\r\n", "\n").split("\n"), 1):
        code = line.split("--")[0].rstrip()
        indent = len(code) - len(code.lstrip())
        while stack and code.strip().startswith("}") and indent <= stack[-1][0]:
            _, start, keys = stack.pop()
            found += [(start, k, c) for k, c in collections.Counter(keys).items() if c > 1]
        m = KEY.match(code)
        if m and stack and indent == stack[-1][0] + 4:
            stack[-1][2].append(re.sub(r"\s", "", m.group(1)))
        if code.endswith("{"):
            stack.append((indent, n, []))
    return found


if __name__ == "__main__":
    bad = 0
    for f in glob.glob(os.path.join(ROOT, "Contents/mods/*/42/media/lua/**/*.lua"), recursive=True):
        for start, key, count in duplicates(f):
            bad += 1
            print("%s:%d: key %s written %d times in one table" % (os.path.relpath(f, ROOT), start, key, count))
    print("duplicate table keys:", bad)
    sys.exit(1 if bad else 0)
