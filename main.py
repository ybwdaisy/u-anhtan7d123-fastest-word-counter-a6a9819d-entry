r"""Fastest Word Counter — make.fun u-anhtan7d123-fastest-word-counter-a6a9819d.

Reads the single test file in /input, writes the 100 most frequent
case-folded tokens to /output/<id>.out, one per line as "token count":
highest count first, ties in code point order. A token is a maximal run
of characters for which str.isalnum() is true, folded with str.casefold().

Speed approach (stdlib only, Python 3.13):
- Work on the raw bytes. A 256-byte translate table lowercases ASCII
  letters, keeps ASCII digits, maps every other ASCII byte to NUL, and
  leaves bytes >= 0x80 untouched; splitting on NUL then yields the runs
  in C. Pure-ASCII runs are already folded and counted as bytes keys.
- Only runs holding non-ASCII bytes are decoded (UTF-8) and re-split
  with the [^\W_]+ pattern, then case-folded per token; the folded
  tokens are counted under their UTF-8 bytes. UTF-8 byte order equals
  code point order, so the bytes keys sort exactly like the tokens.
- A leading UTF-8 byte-order mark is stripped: it is a separator, not
  part of the token that follows it.
"""

import os
import re
from collections import Counter
from heapq import nsmallest

_SPLIT = re.compile(r"[^\W_]+")
_TABLE = bytes(
    (b | 32)
    if 65 <= b <= 90
    else b
    if (48 <= b <= 57 or 97 <= b <= 122)
    else 0
    if b < 128
    else b
    for b in range(256)
)


def main():
    name = os.listdir("/input")[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    counts = Counter(data.translate(_TABLE).split(b"\x00"))
    counts.pop(b"", None)
    for key in list(counts):
        if not key.isascii():
            n = counts.pop(key)
            for tok in _SPLIT.findall(key.decode("utf-8")):
                folded = tok.casefold().encode("utf-8")
                counts[folded] = counts.get(folded, 0) + n
    top = nsmallest(100, counts.items(), key=lambda kv: (-kv[1], kv[0]))
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/output", stem + ".out"), "wb") as f:
        f.write(
            "".join(
                f"{key.decode('utf-8')} {value}\n" for key, value in top
            ).encode("utf-8")
        )


if __name__ == "__main__":
    main()
