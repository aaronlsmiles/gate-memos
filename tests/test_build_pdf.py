import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import build_pdf as b  # noqa: E402

SHORT = """---
project: Demo
memo: feasibility
gate: Gate 0
filed: 1 Dec 2026
written: 2 Dec 2026
---

# Demo: feasibility memo

**Question.** Does it work?
"""
LONG = SHORT + "\n" + "\n\n".join(f"Paragraph {i}. " + "word " * 80 for i in range(40))


def test_frontmatter_all_fields_and_colons():
    meta, body = b.parse_memo(
        "---\nproject: A: the sequel\ngate: Gate 0: go\nmemo: go-no-go\ndecided: 3 Dec 2026\n---\n\n# T\n"
    )
    assert meta == {"project": "A: the sequel", "gate": "Gate 0: go", "memo": "go-no-go", "decided": "3 Dec 2026"}
    assert body.startswith("# T")


def test_header_line():
    meta, _ = b.parse_memo(SHORT)
    assert b.header_line(meta) == "Demo \u00b7 Feasibility memo \u00b7 Gate 0 \u00b7 filed 1 Dec 2026 \u00b7 written 2 Dec 2026"


@pytest.fixture(scope="module")
def renderer():
    try:
        r = b.Renderer()
    except Exception as e:  # Chromium can't launch
        pytest.skip(f"Chromium unavailable: {e}")
    yield r
    r.close()


def test_short_memo_one_page(renderer):
    assert b.check_memo_text(renderer, SHORT)[1] == 1


def test_long_memo_fails(renderer):
    assert b.check_memo_text(renderer, LONG)[1] > 1
