# SPDX-License-Identifier: 0BSD
"""Check that relative Markdown link paths resolve within the repository."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(<?([^\s)>]+)>?\)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


def main():
    checked = 0
    errors = []
    for source in sorted(ROOT.rglob("*.md")):
        relative_source = source.relative_to(ROOT)
        if ".git" in relative_source.parts:
            continue

        fence = None
        for number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            marker = FENCE.match(line)
            if marker:
                token = marker.group(1)
                if fence is None:
                    fence = token
                elif token.startswith(fence):
                    fence = None
                continue
            if fence:
                continue

            for link in LINK.findall(line):
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue

                checked += 1
                target = (source.parent / unquote(url.path)).resolve()
                if not target.is_relative_to(ROOT) or not target.exists():
                    errors.append(f"{relative_source}:{number}: {link}")

    if errors:
        print("Invalid relative links:")
        print("\n".join(errors))
        return 1
    print(f"Checked {checked} relative Markdown links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
